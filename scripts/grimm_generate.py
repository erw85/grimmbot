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
STYLES["fewshot"] = STYLES["fewshot3"]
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


DEFAULTS = {
    "temp": 0.8,                  # some randomness: at 0 the model loops
    "top_p": 0.9,
    "repetition_penalty": 1.1,    # discourage words used recently...
    "repetition_context": 256,    # ...within the last ~200 words (a whole paragraph)
    "max_tokens": 1800,
}
LOOP_WORDS = 50                   # a 50-word run seen 3 times is a loop (never happens in the real tales)
LIST_WINDOW, LIST_MAX = 120, 20   # 20+ "and the/a" in 120 words is a runaway list (real tales: at most 6)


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


def looping(text):
    """True if the reply repeats a long passage, or runs away into an endless list
    ("…and the onions and the garlic and the leeks…", seen with Qwen3-8B)."""
    words = re.findall(r"\S+", text.lower())
    tail = words[-LIST_WINDOW:]
    if sum(1 for a, b in zip(tail, tail[1:]) if a == "and" and b in ("the", "a", "an")) >= LIST_MAX:
        return True
    seen = {}
    for i in range(len(words) - LOOP_WORDS + 1):
        key = " ".join(words[i:i + LOOP_WORDS])
        seen[key] = seen.get(key, 0) + 1
        if seen[key] >= 3:
            return True
    return False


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


# Words that introduce a real person ("my coworker Dave", "our neighbour Mrs Platt").
_RELATIONS = (r"co-?worker|colleague|boss|manager|friend|best friend|neighbou?r|sister|brother|mum|mom|"
              r"mother|dad|father|husband|wife|partner|boyfriend|girlfriend|son|daughter|cousin|aunt|"
              r"uncle|grandmother|grandfather|grandma|grandpa|teacher|roommate|flatmate|landlord|"
              r"landlady|ex|classmate|tenant|employee|student")
_NAME_AFTER_RELATION = re.compile(
    r"\b(?:my|our|his|her|their)\s+(?:(?:old|new|little|big|older|younger|former)\s+)?"
    r"(?:" + _RELATIONS + r")\s+((?:(?:Mr|Mrs|Ms|Miss|Dr)\.?\s+)?[A-Z][a-z'-]+)", re.I)


def names_in(message):
    """Names of real people mentioned in a message, e.g. "my coworker Dave" -> {"Dave"}.

    Only names that follow a relationship word are taken, so the titles of tales
    ("Rumpelstiltskin") and places ("Bremen") are never blocked."""
    names = set()
    for m in _NAME_AFTER_RELATION.finditer(message):
        name = m.group(1).split()[-1].strip(".")
        if name[0].isupper():
            names.add(name)
    return names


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
