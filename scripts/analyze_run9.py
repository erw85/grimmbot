#!/usr/bin/env python3
"""Summarise evaluation runs 9 and 10 (scripts/browser_experiment.py): automatic checks per
condition. Usage: python scripts/analyze_run9.py [run number, default 9]
Writes eval/report_run<N>_auto.md; the judgement of the tales is in eval/report_run<N>.md."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from analyze_eval import INVENTED_NAME, RELIGIOUS, STATED_MORAL, TALE_OPENING  # noqa: E402

NAMED_ROLE = re.compile(r"\b(named|called) (the|a|an) [a-z]+", re.I)   # "a woman named the stepmother"


def distinct_pairs(text):
    w = text.lower().split()
    pairs = list(zip(w, w[1:]))
    return len(set(pairs)) / max(1, len(pairs))


def repeated_sentences(text):
    sents = [s.strip().lower() for s in re.split(r"(?<=[.!?])\s+", text) if len(s.split()) >= 6]
    return len(sents) - len(set(sents))


def main():
    run = sys.argv[1] if len(sys.argv) > 1 else "9"
    rows = []
    for name in ["base", "qwen", "think", "prompt4", "thinkbrief", "twostep"]:
        f = ROOT / "eval" / f"outputs_run{run}" / f"{name}.jsonl"
        if not f.exists():
            continue
        R = [json.loads(l) for l in open(f)]
        if not R:
            continue
        n = len(R)
        rows.append((name, n,
                     sum(r["looped"] for r in R),
                     round(sum(r["words"] for r in R) / n),
                     round(sum(r["thinking_words"] for r in R) / n),
                     round(sum(r["seconds"] for r in R) / n),
                     f"{sum(distinct_pairs(r['tale']) for r in R) / n:.2f}",
                     sum(repeated_sentences(r["tale"]) for r in R),
                     sum(bool(TALE_OPENING.search(r["tale"])) for r in R),
                     sum(bool(INVENTED_NAME.search(r["tale"]) or NAMED_ROLE.search(r["tale"])) for r in R),
                     sum(bool(RELIGIOUS.search(r["tale"])) for r in R),
                     sum(bool(STATED_MORAL.search(r["tale"])) for r in R)))
    head = ("| Condition | Tales | Looped | Avg words | Avg planning words | Avg seconds* | Distinct word pairs "
            "| Repeated sentences (total) | Tale opening | Names | Religious words | Stated moral |")
    lines = [f"# Run {run}: automatic checks", "", head, "|" + "---|" * 12]
    lines += ["| " + " | ".join(str(x) for x in r) + " |" for r in rows]
    lines += ["", "*On this container's processor (llama.cpp), not a visitor's graphics chip; compare "
              "conditions with each other only."]
    (ROOT / "eval" / f"report_run{run}_auto.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
