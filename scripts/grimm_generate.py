"""Shared helpers for running GrimmBot on the Mac: load a training checkpoint and
generate a reply with sampling settings and a loop guard.

The fine-tuned model can fall into loops, repeating whole paragraphs (it learned
the Grimm habit of telling the same episode three times a little too well). The
guard stops a reply as soon as the same long run of words has appeared three
times, and reports that it did.
"""
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "space"))
# Generation settings and the loop and name guards are shared with the app.
from grimm_core import DEFAULTS, LIST_MAX, LIST_WINDOW, LOOP_REPEATS, LOOP_WORDS, looping, names_in  # noqa: E402,F401

BASE_MODEL = "mlx-community/Qwen3-4B-Instruct-2507-4bit"
ADAPTERS = ROOT / "adapters" / "grimmbot"
SYSTEM_PROMPT = (ROOT / "training" / "system_prompt.txt").read_text().strip()

# Prompt styles:
#   "trained":  the short system prompt used in fine-tuning (for adapters).
#   "fewshot1": detailed instructions + 2 examples (evaluation run 5: coherent, soft).
#   "fewshot2": stricter instructions + 3 harsher examples (run 6: rules hold, plots muddled).
#   "fewshot3": fewshot1 plus only the two key rules (no names; never state the moral).
#   "fewshot":  the current choice, fewshot3.
# Few-shot styles are for the untrained model: run 4 showed fine-tuning broke the
# base model's ability to hold a plot, while the base model kept it.
PROMPTS = ROOT / "prompting"
STYLES = {
    "fewshot1": ("system_prompt_fewshot_v1.txt", ["N016", "N029"]),
    "fewshot2": ("system_prompt_fewshot_v2.txt", ["N016", "N019", "N007"]),
    "fewshot3": ("system_prompt_fewshot_v3.txt", ["N016", "N029"]),
}
STYLES["fewshot"] = STYLES["fewshot3"]   # same text as space/system_prompt.txt and space/examples.json
STYLE_NAMES = ["trained"] + sorted(STYLES)


def _fewshot_turns(examples):
    import json
    tales = {t["id"]: t for t in map(json.loads, (ROOT / "data" / "new_tales.jsonl").open())}
    turns = []
    for tid in examples:
        turns += [{"role": "user", "content": tales[tid]["prompt"]},
                  {"role": "assistant", "content": tales[tid]["tale"]}]
    return turns


def messages_for(user_message, style="trained"):
    if style in STYLES:
        prompt_file, examples = STYLES[style]
        system = (PROMPTS / prompt_file).read_text().strip()
        return ([{"role": "system", "content": system}] + _fewshot_turns(examples)
                + [{"role": "user", "content": user_message}])
    return [{"role": "system", "content": SYSTEM_PROMPT}, {"role": "user", "content": user_message}]


def load_bot(checkpoint="448", model=BASE_MODEL, adapters=ADAPTERS):
    """Load the base model with the adapters saved at `checkpoint` (an iteration
    number, "final" for adapters.safetensors, or "base" for no adapters)."""
    from mlx_lm import load
    if checkpoint == "base":
        return load(model)
    adapters = Path(adapters)
    src = adapters / ("adapters.safetensors" if checkpoint == "final"
                      else f"{int(checkpoint):07d}_adapters.safetensors")
    if not src.exists():
        sys.exit(f"no saved checkpoint {src}")
    # mlx-lm loads "adapters.safetensors" from a folder, so give each checkpoint
    # its own folder (kept, since the weights may be read lazily).
    folder = adapters / f"checkpoint-{checkpoint}"
    folder.mkdir(exist_ok=True)
    shutil.copy(adapters / "adapter_config.json", folder / "adapter_config.json")
    shutil.copy(src, folder / "adapters.safetensors")
    return load(model, adapter_path=str(folder))


def training_reply_prefix(tokenizer):
    """Text the chat template put at the start of every reply during training.

    For Qwen3-4B-Instruct-2507 this is an empty "<think>\n\n</think>\n\n" block:
    rendering a whole conversation (as training did) inserts it before the
    assistant's words, but the prompt for a new reply ends just before it. The
    fine-tuned model learned to write it first and, unable to produce the
    opening tag, starts replies with junk. Putting the block in the prompt
    makes a new reply start exactly where training replies did.
    """
    marker = "GRIMMBOT-REPLY-MARKER"
    msgs = [{"role": "system", "content": SYSTEM_PROMPT}, {"role": "user", "content": "Q"}]
    full = tokenizer.apply_chat_template(msgs + [{"role": "assistant", "content": marker}], tokenize=False)
    gen = tokenizer.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True)
    if full.startswith(gen) and marker in full:
        return full[len(gen):full.index(marker)]
    return ""


def reply(model, tokenizer, user_message, settings=None, on_text=None, match_training=True,
          style="trained"):
    """Generate a reply; with the fewshot style, also apply the name guard.

    Name guard: if the message names someone (e.g. "my coworker Dave") and the
    tale uses that name, the tale is written again with an explicit instruction not
    to, because a tale must never punish a real, named person (PLAN.md 1.2).
    Returns (text, looped)."""
    text, looped = _reply(model, tokenizer, user_message, settings, on_text, match_training, style)
    names = names_in(user_message)
    used = sorted(n for n in names if re.search(r"\b" + re.escape(n) + r"\b", text))
    if style in STYLES and used:
        if on_text:
            on_text("\n\n[rewriting without the name " + ", ".join(used) + "]\n\n")
        note = (f"\n\n(Do not use the name {', '.join(used)} anywhere in the tale; "
                "call that person by what they are instead.)")
        text, looped = _reply(model, tokenizer, user_message + note, settings, on_text, match_training, style)
    return text, looped


def _reply(model, tokenizer, user_message, settings=None, on_text=None, match_training=True,
           style="trained"):
    """Generate a reply to one message. Returns (text, looped).

    on_text, if given, is called with each new piece of text as it is produced
    (for printing as it goes). match_training adds the reply prefix the model saw
    in training (see training_reply_prefix); turn it off for the untrained model.
    style picks the prompt: "trained" or "fewshot" (see messages_for)."""
    from mlx_lm import stream_generate
    from mlx_lm.sample_utils import make_logits_processors, make_sampler
    s = {**DEFAULTS, **(settings or {})}
    # enable_thinking=False switches off the "thinking" mode of hybrid models such
    # as Qwen3-8B (their template then adds an empty think block, so the reply is
    # the tale itself); templates without that switch ignore it.
    prompt = tokenizer.apply_chat_template(messages_for(user_message, style),
                                           tokenize=False, add_generation_prompt=True,
                                           enable_thinking=False)
    if match_training:
        prompt += training_reply_prefix(tokenizer)
    sampler = make_sampler(temp=s["temp"], top_p=s["top_p"])
    processors = make_logits_processors(repetition_penalty=s["repetition_penalty"],
                                        repetition_context_size=s["repetition_context"])
    text, looped, n = "", False, 0
    for chunk in stream_generate(model, tokenizer, prompt, max_tokens=s["max_tokens"],
                                 sampler=sampler, logits_processors=processors):
        text += chunk.text
        if on_text:
            on_text(chunk.text)
        n += 1
        if n % 40 == 0 and looping(text):
            looped = True
            break
    return text, looped
