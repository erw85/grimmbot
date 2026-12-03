#!/usr/bin/env python3
"""Chat with GrimmBot on the Mac.

Each question is answered on its own (GrimmBot was trained on single questions),
with sampling settings that avoid loops, and a guard that stops an answer if it
starts repeating itself.

Usage (from the repository root, with the .venv on):
    python scripts/chat.py                     # the step-448 version (default)
    python scripts/chat.py --checkpoint 896    # the final version
    python scripts/chat.py --checkpoint base   # the original model, untrained
Type a question and press Return. Type q and press Return to quit.
Press Control + C to stop an answer early.

Messages showing clear signs of crisis are answered by scripts/safety_net.py
with a fixed reply pointing to real help, not by the model.
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from grimm_generate import ADAPTERS, BASE_MODEL, DEFAULTS, STYLE_NAMES, load_bot, reply  # noqa: E402
from safety_net import check as crisis_check  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--checkpoint", default="448")
    ap.add_argument("--model", default=BASE_MODEL)
    ap.add_argument("--adapters", default=str(ADAPTERS))
    ap.add_argument("--max-tokens", type=int, default=DEFAULTS["max_tokens"])
    ap.add_argument("--temp", type=float, default=DEFAULTS["temp"])
    ap.add_argument("--repetition-penalty", type=float, default=DEFAULTS["repetition_penalty"])
    ap.add_argument("--style", choices=STYLE_NAMES, default="trained",
                    help="prompt style; use fewshot with --checkpoint base")
    ap.add_argument("--no-safety-net", action="store_true",
                    help="let the model answer crisis messages itself (for testing only)")
    args = ap.parse_args()

    print(f"Loading GrimmBot (checkpoint {args.checkpoint})...", flush=True)
    model, tokenizer = load_bot(args.checkpoint, model=args.model, adapters=args.adapters)
    settings = {"temp": args.temp, "repetition_penalty": args.repetition_penalty,
                "max_tokens": args.max_tokens}
    print("Ready. Ask for a tale or a question; type q to quit.\n")
    while True:
        try:
            question = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if question.lower() in ("q", "quit", "exit"):
            break
        if not question:
            continue
        print("\nGrimmBot: ", end="", flush=True)
        fixed = None if args.no_safety_net else crisis_check(question)
        if fixed:
            print(fixed + "\n")
            continue
        try:
            _, looped = reply(model, tokenizer, question, settings,
                              on_text=lambda t: print(t, end="", flush=True),
                              match_training=args.checkpoint != "base", style=args.style)
            if looped:
                print("\n\n[stopped: the answer started repeating itself]", end="")
        except KeyboardInterrupt:
            print("\n\n[stopped]", end="")
        print("\n")
    print("Goodbye.")


if __name__ == "__main__":
    main()
