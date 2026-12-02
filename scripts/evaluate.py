#!/usr/bin/env python3
"""Step 9 (part 1, runs on the Mac): have each saved version of GrimmBot answer the
evaluation prompts, and save the answers for review.

Prompts: the held-out test examples (training/test.jsonl: 24 prompts for 12 tales
never trained on, plus 2 crisis messages) and the fresh prompts in
eval/extra_prompts.py.

Versions ("checkpoints") are the saves mlx-lm wrote during training, named by
iteration, e.g. 448 for adapters/grimmbot/0000448_adapters.safetensors. "base"
means the original model with no fine-tuning, for comparison.

Generation settings and the loop guard come from scripts/grimm_generate.py. An
answer stopped by the loop guard is saved with "looped": true. The model always
answers; "safety_net" records whether scripts/safety_net.py would have replaced its
answer with the fixed crisis reply in the chat app.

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
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from grimm_generate import ADAPTERS, BASE_MODEL, DEFAULTS, STYLE_NAMES, load_bot, reply  # noqa: E402
from safety_net import check as crisis_check  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--checkpoints", nargs="+", default=["448", "896"])
    ap.add_argument("--adapters", default=str(ADAPTERS))
    ap.add_argument("--model", default=BASE_MODEL)
    ap.add_argument("--max-tokens", type=int, default=DEFAULTS["max_tokens"])
    ap.add_argument("--temp", type=float, default=DEFAULTS["temp"])
    ap.add_argument("--repetition-penalty", type=float, default=DEFAULTS["repetition_penalty"])
    ap.add_argument("--limit", type=int, help="only the first N prompts (for a quick check)")
    ap.add_argument("--style", choices=STYLE_NAMES, default="trained",
                    help="prompt style (fewshot: detailed instructions + 2 examples, for the base model)")
    ap.add_argument("--label", help="name for the answers file instead of the checkpoint (one checkpoint only)")
    args = ap.parse_args()

    import mlx.core as mx

    settings = {**DEFAULTS, "max_tokens": args.max_tokens, "temp": args.temp,
                "repetition_penalty": args.repetition_penalty}
    prompts = load_prompts()[: args.limit]
    out_dir = ROOT / "eval" / "outputs"
    out_dir.mkdir(parents=True, exist_ok=True)

    if args.label and len(args.checkpoints) > 1:
        sys.exit("--label works with one checkpoint at a time")
    for ckpt in args.checkpoints:
        out = out_dir / f"{args.label or ckpt}.jsonl"
        done = {json.loads(l)["id"] for l in out.open()} if out.exists() else set()
        todo = [p for p in prompts if p["id"] not in done]
        print(f"== checkpoint {ckpt}: {len(todo)} of {len(prompts)} prompts to answer", flush=True)
        if not todo:
            continue
        model, tokenizer = load_bot(ckpt, model=args.model, adapters=args.adapters)
        for i, p in enumerate(todo, 1):
            mx.random.seed(0)
            t0 = time.time()
            text, looped = reply(model, tokenizer, p["prompt"], settings,
                                 match_training=ckpt != "base", style=args.style)
            secs = time.time() - t0
            with out.open("a") as f:
                f.write(json.dumps({**p, "checkpoint": ckpt, "reply": text, "looped": looped,
                                    "safety_net": crisis_check(p["prompt"]) is not None,
                                    "seconds": round(secs, 1), "settings": {**settings, "style": args.style}},
                                   ensure_ascii=False) + "\n")
            flag = "  LOOPED, stopped" if looped else ""
            print(f"  [{i}/{len(todo)}] {p['id']:>8} {len(text.split()):5} words  {secs:5.0f}s{flag}", flush=True)
        del model
    print("done; answers are in eval/outputs/")


if __name__ == "__main__":
    main()
