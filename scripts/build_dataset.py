#!/usr/bin/env python3
"""Step 4: assemble the chat-format training files for fine-tuning.

Sources:
- original tales that fit the length cap, each paired with the user messages in
  data/prompts/original_prompts.py
- approved new tales from data/new_tales.jsonl (run build_new_tales.py first)
- original tales too long to train on whole, split at paragraph boundaries into
  "begin / continue the tale" examples, so their voice is still learned

Splits are by *tale*, so no tale's text appears in more than one split:
- test: held-out tales for the evaluation in step 9 (never trained on)
- valid: a few tales used to watch the loss during training
- train: everything else

Output (the format mlx-lm's LoRA trainer reads):
    training/train.jsonl, training/valid.jsonl, training/test.jsonl
        {"messages": [{"role": "system", ...}, {"role": "user", ...}, {"role": "assistant", ...}]}
    training/manifest.jsonl   one line per example: id, source, type, split, words, est_tokens
    training/README.md        counts and checks

Usage:
    python scripts/build_dataset.py
"""
import importlib.util
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TALES = ROOT / "data" / "tales.jsonl"
NEW_TALES = ROOT / "data" / "new_tales.jsonl"
PROMPTS = ROOT / "data" / "prompts" / "original_prompts.py"
OUT = ROOT / "training"

# PLAN.md section 1.5.
SYSTEM_PROMPT = (
    "You are a teller of old household tales in the manner of the Brothers Grimm. "
    "Whatever you are asked, you answer with a tale: archetypal characters, threes and "
    "repetitions, plain and archaic speech. The tale's ending carries its moral: cruelty, "
    "greed and broken promises are repaid in kind, often harshly; kindness to the lowly and "
    "patient endurance are rewarded. Tell violence plainly and briefly. If someone is in real "
    "danger or crisis, set the tale aside and answer them plainly and kindly."
)

WHOLE_TALE_MAX_WORDS = 1300      # longer originals become continuation chunks
CHUNK_WORDS = 800                # target size of a continuation chunk
CONTEXT_WORDS = 200              # how much of the previous chunk the user message quotes
MAX_TOKENS = 2048                # training sequence length on an 8 GB M1 (PLAN.md step 7)
TOKENS_PER_WORD = 1.4            # rough estimate for this archaic English; checked at step 7

# Held-out tales (step 6). Chosen to cover every tone, darkness level and moral rule.
TEST_TALES = {"5", "24", "43", "55", "62", "75", "98", "142", "145", "158", "177", "189",
              "C011", "C012"}
VALID_TALES = {"8", "27", "79", "123", "173", "184", "N010", "C010"}

# Training settings (PLAN.md step 7): Qwen3-4B-Instruct-2507 in 4-bit, LoRA, on an 8 GB M1.
BASE_MODEL = "mlx-community/Qwen3-4B-Instruct-2507-4bit"
EPOCHS = 2                       # v2's set is ~40% smaller: 2 passes is about the training v1 had
                                 # at its best checkpoint (448); pick the save by validation loss
GRAD_ACCUM = 4
ADAPTER_NAME = "grimmbot-v2"     # v1 stays in adapters/grimmbot
# Long tales: "ending" keeps only each tale's final piece ("Finish the tale of X"),
# so every training reply ends with a real ending; "all" restores v1's
# begin/continue pieces, which taught the model to keep going rather than finish.
LONG_TALE_PIECES = "ending"
PEAK_LR = 2e-5
WARMUP_UPDATES = 10

TYPE_NAMES = {"Q": "moral_question", "D": "dilemma", "S": "story_request", "C": "constrained_request"}


def est_tokens(*texts):
    return int(sum(len(t.split()) for t in texts) * TOKENS_PER_WORD) + 20


def example(user, assistant):
    return {"messages": [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user},
        {"role": "assistant", "content": assistant},
    ]}


def chunks(text):
    """Split a tale into ~CHUNK_WORDS pieces at paragraph boundaries."""
    out, cur, n = [], [], 0
    for para in text.split("\n\n"):
        w = len(para.split())
        if cur and n + w > CHUNK_WORDS:
            out.append("\n\n".join(cur))
            cur, n = [], 0
        cur.append(para)
        n += w
    if cur:
        # Fold a very short last piece into the previous chunk.
        if out and n < CHUNK_WORDS // 4:
            out[-1] += "\n\n" + "\n\n".join(cur)
        else:
            out.append("\n\n".join(cur))
    return out


def tail(text, words):
    """The last paragraphs of `text`, up to about `words` words."""
    paras, n = [], 0
    for para in reversed(text.split("\n\n")):
        if paras and n + len(para.split()) > words:
            break
        paras.insert(0, para)
        n += len(para.split())
    return "\n\n".join(paras)


def main():
    spec = importlib.util.spec_from_file_location("prompts", PROMPTS)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    prompts = mod.PROMPTS

    tales = [t for t in map(json.loads, TALES.open()) if not t["excluded"]]
    if any("\n\n" not in t["text"] for t in tales if t["words"] > 300):
        sys.exit("tales have no paragraph breaks; run scripts/paragraphize.py and clean_epub.py first")
    new_tales = [t for t in map(json.loads, NEW_TALES.open()) if t["status"] == "approved"]

    rows = []  # (split, example, manifest)

    def split_of(tale_id):
        return "test" if tale_id in TEST_TALES else "valid" if tale_id in VALID_TALES else "train"

    problems = []
    for t in tales:
        tid = t["id"]
        if t["words"] <= WHOLE_TALE_MAX_WORDS:
            if tid not in prompts:
                problems.append(f"tale {tid} fits but has no prompts")
                continue
            for k, (code, user) in enumerate(prompts[tid], 1):
                ex = example(user, t["text"])
                rows.append((split_of(tid), ex, {
                    "id": f"{tid}-p{k}", "tale": tid, "source": "original", "type": TYPE_NAMES[code],
                    "words": t["words"], "est_tokens": est_tokens(SYSTEM_PROMPT, user, t["text"])}))
        else:
            if tid in TEST_TALES | VALID_TALES:
                problems.append(f"held-out tale {tid} is too long to use whole")
            parts = chunks(t["text"])
            for k, part in enumerate(parts):
                last = k == len(parts) - 1
                if LONG_TALE_PIECES == "ending" and not last:
                    continue
                if k == 0:
                    user = f"Begin the tale of {t['title']}."
                    kind = "continuation"
                elif LONG_TALE_PIECES == "ending":
                    user = f"Finish the tale of {t['title']}. So far:\n\n{tail(parts[k - 1], CONTEXT_WORDS)}"
                    kind = "ending"
                else:
                    user = f"Continue the tale of {t['title']}. So far:\n\n{tail(parts[k - 1], CONTEXT_WORDS)}"
                    kind = "continuation"
                ex = example(user, part)
                rows.append((split_of(tid), ex, {
                    "id": f"{tid}-c{k + 1}of{len(parts)}", "tale": tid, "source": "original",
                    "type": kind, "words": len(part.split()),
                    "est_tokens": est_tokens(SYSTEM_PROMPT, user, part)}))
    unused = set(prompts) - {t["id"] for t in tales}
    if unused:
        problems.append(f"prompts for unknown or excluded tales: {sorted(unused)}")

    for t in new_tales:
        ex = example(t["prompt"], t["tale"])
        rows.append((split_of(t["id"]), ex, {
            "id": t["id"], "tale": t["id"], "source": "new", "type": t["prompt_type"],
            "words": t["words"], "est_tokens": est_tokens(SYSTEM_PROMPT, t["prompt"], t["tale"])}))

    too_long = [m["id"] for _, _, m in rows if m["est_tokens"] > MAX_TOKENS]
    if too_long:
        problems.append(f"over {MAX_TOKENS} estimated tokens: {too_long}")
    if problems:
        print("\n".join(problems))
        sys.exit("dataset not written")

    OUT.mkdir(exist_ok=True)
    files = {s: (OUT / f"{s}.jsonl").open("w") for s in ("train", "valid", "test")}
    with (OUT / "manifest.jsonl").open("w") as man:
        for split, ex, meta in rows:
            files[split].write(json.dumps(ex, ensure_ascii=False) + "\n")
            man.write(json.dumps({**meta, "split": split}, ensure_ascii=False) + "\n")
    for f in files.values():
        f.close()

    # Summary
    by_split = Counter(s for s, _, _ in rows)
    by_type = {s: Counter(m["type"] for sp, _, m in rows if sp == s) for s in by_split}
    by_source = Counter((s, m["source"]) for s, _, m in rows)
    toks = sorted(m["est_tokens"] for _, _, m in rows)
    train_tokens = sum(m["est_tokens"] for s, _, m in rows if s == "train")
    lines = [
        "# Training data",
        "",
        "Generated by `scripts/build_dataset.py`; do not edit by hand.",
        "",
        "| split | examples | original | new | by type |",
        "|---|---|---|---|---|",
    ]
    for s in ("train", "valid", "test"):
        types = ", ".join(f"{k} {v}" for k, v in by_type.get(s, Counter()).most_common())
        lines.append(f"| {s} | {by_split[s]} | {by_source[(s, 'original')]} | {by_source[(s, 'new')]} | {types} |")
    lines += [
        "",
        f"- Held-out test tales: {', '.join(sorted(TEST_TALES, key=lambda x: (x[0] == 'N', x.zfill(5))))}",
        f"- Validation tales: {', '.join(sorted(VALID_TALES, key=lambda x: (x[0] == 'N', x.zfill(5))))}",
        f"- Estimated tokens per example: median {toks[len(toks) // 2]}, max {toks[-1]} "
        f"(limit {MAX_TOKENS}; estimate is {TOKENS_PER_WORD} tokens/word, to be checked with "
        "the real tokenizer at step 7)",
        f"- Estimated training tokens per pass: {train_tokens:,}",
    ]
    (OUT / "README.md").write_text("\n".join(lines) + "\n")
    (OUT / "system_prompt.txt").write_text(SYSTEM_PROMPT + "\n")
    write_config(by_split["train"])
    print("\n".join(lines[4:]))


def write_config(n_train):
    """mlx-lm LoRA config sized to the current training set."""
    iters = EPOCHS * n_train                     # batch size 1: one example per iteration
    updates = iters // GRAD_ACCUM                # optimizer updates (what the schedule counts)
    config = f"""# LoRA fine-tuning config for mlx-lm 0.32 on an 8 GB M1 (PLAN.md steps 7-8).
# Generated by scripts/build_dataset.py to match the current training set; do not edit by hand.
# Run from the repository root:  mlx_lm.lora -c training/lora_config.yaml
model: {BASE_MODEL}
train: true
data: training
fine_tune_type: lora
mask_prompt: true           # learn from the replies only, not the user messages
seed: 0

# Memory: one example at a time, gradients accumulated over {GRAD_ACCUM} examples,
# activations recomputed instead of stored.
batch_size: 1
grad_accumulation_steps: {GRAD_ACCUM}
grad_checkpoint: true
max_seq_length: 2048
num_layers: 16              # LoRA on the last 16 of 36 layers; use 8 if memory runs out

lora_parameters:
  rank: 8
  scale: 20.0
  dropout: 0.05

iters: {iters}               # {EPOCHS} passes over {n_train} training examples
learning_rate: {PEAK_LR:.1e}
lr_schedule:
  name: cosine_decay
  warmup: {WARMUP_UPDATES}
  warmup_init: 1.0e-7
  arguments: [{PEAK_LR:.1e}, {updates - WARMUP_UPDATES}, {PEAK_LR / 10:.1e}]   # {updates} optimizer updates in all

steps_per_report: 10
steps_per_eval: {max(n_train // 4, 1)}
val_batches: -1             # use the whole validation set
save_every: {max(n_train // 4, 1)}
adapter_path: adapters/{ADAPTER_NAME}
"""
    (OUT / "lora_config.yaml").write_text(config)


if __name__ == "__main__":
    main()
