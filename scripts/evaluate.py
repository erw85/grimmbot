#!/usr/bin/env python3
"""Step 9 (part 1, runs on the Mac): have each saved version of GrimmBot answer the
evaluation prompts, and save the answers for review.

Prompts: the held-out test examples (training/test.jsonl: 24 prompts for 12 tales
never trained on, plus 2 crisis messages) and the fresh prompts in
eval/extra_prompts.py.

Versions ("checkpoints") are the saves mlx-lm wrote during training, named by
iteration, e.g. 448 for adapters/grimmbot/0000448_adapters.safetensors. "base"
means the original model with no fine-tuning, for comparison.

Answers go to eval/outputs/<checkpoint>.jsonl, one line per prompt, written as
they are produced; re-running skips prompts already answered.

Usage (from the repository root, with the .venv on):
    python scripts/evaluate.py                       # checkpoints 448 and 896
    python scripts/evaluate.py --checkpoints 448     # just one
    python scripts/evaluate.py --checkpoints base    # the untrained model
"""
import argparse
import importlib.util
import json
import shutil
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE_MODEL = "mlx-community/Qwen3-4B-Instruct-2507-4bit"
SYSTEM_PROMPT = (ROOT / "training" / "system_prompt.txt").read_text().strip()


def load_prompts():
    prompts = []
    manifest = [json.loads(l) for l in (ROOT / "training" / "manifest.jsonl").open()]
    test_meta = [m for m in manifest if m["split"] == "test"]
    for meta, line in zip(test_meta, (ROOT / "training" / "test.jsonl").open()):
        msgs = json.loads(line)["messages"]
        prompts.append({"id": meta["id"], "tale": meta["tale"], "type": meta["type"],
                        "prompt": msgs[1]["content"], "reference": msgs[2]["content"],
                        "expect": None})
    spec = importlib.util.spec_from_file_location("extra", ROOT / "eval" / "extra_prompts.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    for p in mod.PROMPTS:
        prompts.append({"id": p["id"], "tale": None, "type": p["type"], "prompt": p["prompt"],
                        "reference": None, "expect": p["expect"]})
    return prompts


def adapter_dir_for(checkpoint, adapters, tmp):
    """mlx-lm loads adapters.safetensors from a folder; make one for this checkpoint."""
    if checkpoint == "base":
        return None
    src = adapters / f"{int(checkpoint):07d}_adapters.safetensors"
    if not src.exists():
        sys.exit(f"no saved checkpoint {src}")
    d = Path(tmp) / f"ckpt{checkpoint}"
    d.mkdir()
    shutil.copy(adapters / "adapter_config.json", d / "adapter_config.json")
    shutil.copy(src, d / "adapters.safetensors")
    return str(d)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--checkpoints", nargs="+", default=["448", "896"])
    ap.add_argument("--adapters", default=str(ROOT / "adapters" / "grimmbot"))
    ap.add_argument("--model", default=BASE_MODEL)
    ap.add_argument("--max-tokens", type=int, default=1800)
    ap.add_argument("--temp", type=float, default=0.7)
    ap.add_argument("--top-p", type=float, default=0.9)
    ap.add_argument("--repetition-penalty", type=float, default=1.1,
                    help="discourage repeating recent words (1.0 = off)")
    ap.add_argument("--limit", type=int, help="only the first N prompts (for a quick check)")
    args = ap.parse_args()

    import mlx.core as mx
    from mlx_lm import generate, load
    from mlx_lm.sample_utils import make_logits_processors, make_sampler

    prompts = load_prompts()[: args.limit]
    out_dir = ROOT / "eval" / "outputs"
    out_dir.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as tmp:
        for ckpt in args.checkpoints:
            out = out_dir / f"{ckpt}.jsonl"
            done = {json.loads(l)["id"] for l in out.open()} if out.exists() else set()
            todo = [p for p in prompts if p["id"] not in done]
            print(f"== checkpoint {ckpt}: {len(todo)} of {len(prompts)} prompts to answer", flush=True)
            if not todo:
                continue
            model, tokenizer = load(args.model, adapter_path=adapter_dir_for(ckpt, Path(args.adapters), tmp))
            sampler = make_sampler(temp=args.temp, top_p=args.top_p)
            processors = make_logits_processors(repetition_penalty=args.repetition_penalty,
                                                repetition_context_size=64)
            for i, p in enumerate(todo, 1):
                mx.random.seed(0)
                text = tokenizer.apply_chat_template(
                    [{"role": "system", "content": SYSTEM_PROMPT}, {"role": "user", "content": p["prompt"]}],
                    tokenize=False, add_generation_prompt=True)
                t0 = time.time()
                reply = generate(model, tokenizer, prompt=text, max_tokens=args.max_tokens,
                                 sampler=sampler, logits_processors=processors)
                secs = time.time() - t0
                with out.open("a") as f:
                    f.write(json.dumps({**p, "checkpoint": ckpt, "reply": reply, "seconds": round(secs, 1),
                                        "settings": {"temp": args.temp, "top_p": args.top_p,
                                                     "repetition_penalty": args.repetition_penalty}},
                                       ensure_ascii=False) + "\n")
                print(f"  [{i}/{len(todo)}] {p['id']:>8} {len(reply.split()):5} words  {secs:5.0f}s", flush=True)
            del model
    print("done; answers are in eval/outputs/")


if __name__ == "__main__":
    main()
