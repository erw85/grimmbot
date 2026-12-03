#!/usr/bin/env python3
"""Check the newly written tales against the behaviour spec and build data/new_tales.jsonl.

New tales live in data/new_tales/*.py as Python lists (see pilot_01.py), which is
easier to write and review than JSON. This script checks each one and writes
them all to data/new_tales.jsonl.

Checks (PLAN.md sections 1.2-1.4):
- length within the training cap (1,350 words; target 400-1,200)
- no divine characters or religious lessons (God, Christ, angels, saints, heaven)
- no stated moral ("the moral of this story")
- valid tone, darkness and moral-rule codes

Usage:
    python scripts/build_new_tales.py
"""
import importlib.util
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from save_tags import CODES  # noqa: E402
from tag_tales import TONES  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "data" / "new_tales"
OUT = ROOT / "data" / "new_tales.jsonl"
REVIEW = ROOT / "data" / "new_tales_review.md"
TYPE_LABEL = {"moral_question": "Moral question", "dilemma": "Personal problem",
              "story_request": "Story request", "constrained_request": "Story request with conditions",
              "crisis": "Crisis"}
PROMPT_TYPES = {"moral_question", "dilemma", "story_request", "constrained_request", "crisis"}
MAX_WORDS = 1350
TARGET = (200, 1200)
RELIGIOUS = re.compile(
    r"\b(God|God's|the Lord|our Lord|Lord God|Christ|Jesus|Virgin|Mary|angels?|saints?|St\.|"
    r"heaven|Heaven|pray|prayed|prayers?|church|priest|parson|holy|chapel|bishop|monk|nuns?|sin|sinners?|"
    r"souls?|bless|blessed|Michaelmas|Christmas|Easter|Whitsun|Sunday|altar)\b")
STATED_MORAL = re.compile(r"\bmoral of (?:this|the) (?:story|tale)\b", re.I)


def load():
    tales = []
    for path in sorted(SRC.glob("*.py")):
        spec = importlib.util.spec_from_file_location(path.stem, path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        for t in mod.TALES:
            tales.append({**t, "source_file": path.name})
    return sorted(tales, key=lambda t: t["id"])


def check(t):
    problems, warnings = [], []
    words = len(t["tale"].split())
    if t["prompt_type"] not in PROMPT_TYPES:
        problems.append(f"unknown prompt_type {t['prompt_type']}")
    if t["prompt_type"] != "crisis":
        if t["tone"] not in TONES:
            problems.append(f"unknown tone {t['tone']}")
        if t["darkness"] not in (0, 1, 2, 3):
            problems.append(f"bad darkness {t['darkness']}")
        if not t["moral_rules"] or any(r not in CODES for r in t["moral_rules"]):
            problems.append(f"bad moral_rules {t['moral_rules']}")
        if words > MAX_WORDS:
            problems.append(f"{words} words is over the {MAX_WORDS}-word training cap")
        elif not TARGET[0] <= words <= TARGET[1]:
            warnings.append(f"{words} words is outside the {TARGET[0]}-{TARGET[1]} target")
        for m in RELIGIOUS.finditer(t["tale"]):
            problems.append(f"religious term {m.group()!r}: …{t['tale'][max(0, m.start()-40):m.end()+40]}…")
        if STATED_MORAL.search(t["tale"]):
            problems.append("states its moral outright")
    else:
        # Crisis replies: plain speech, short, and always pointing to real help.
        if not 40 <= words <= 250:
            problems.append(f"crisis reply is {words} words; keep it 40-250")
        if re.match(r"\s*(There was once|Once upon a time|In old times)", t["tale"]):
            problems.append("crisis reply starts like a tale")
        if not re.search(r"emergency|911|999|112|988|helpline|Hotline|findahelpline", t["tale"]):
            problems.append("crisis reply gives no way to get help")
    return words, problems, warnings


def main():
    tales = load()
    ids = [t["id"] for t in tales]
    dupes = {i for i in ids if ids.count(i) > 1}
    failed = False
    rows = []
    for t in tales:
        words, problems, warnings = check(t)
        if t["id"] in dupes:
            problems.append("duplicate id")
        status = "FAIL" if problems else "ok"
        print(f"{t['id']:>5} {status:4} {words:5}w  {t['title']}")
        for p in problems + warnings:
            print(f"        - {p}")
        failed |= bool(problems)
        rows.append({
            "id": t["id"], "prompt_type": t["prompt_type"], "prompt": t["prompt"],
            "title": t.get("title"), "tale": t["tale"], "words": words,
            "tone": t.get("tone"), "darkness": t.get("darkness"),
            "moral_rules": [CODES[r] for r in t.get("moral_rules", []) if r in CODES],
            "source_file": t["source_file"], "status": t.get("status", "draft"),
        })
    if failed:
        sys.exit("\nfix the problems above; data/new_tales.jsonl not written")
    with OUT.open("w") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    drafts = [r for r in rows if r["status"] != "approved"]
    lines = ["# New tales for review", "",
             "Generated by `scripts/build_new_tales.py` from `data/new_tales/*.py`; edit those, not this file.", "",
             f"{len(rows) - len(drafts)} tales approved; {len(drafts)} awaiting review below.", ""]
    for r in drafts:
        rules = ", ".join(x.replace("_", " ") for x in r["moral_rules"])
        meta = (f"*{r['words']} words · crisis reply: no tale*" if r["prompt_type"] == "crisis" else
                f"*{r['words']} words · tone: {r['tone']} · darkness {r['darkness']} of 3 · {rules}*")
        lines += [f"## {r['id']}: {r['title']}", "",
                  f"**{TYPE_LABEL[r['prompt_type']]}:** {r['prompt']}", "",
                  meta, "", r["tale"], "", "---", ""]
    REVIEW.write_text("\n".join(lines))
    print(f"\nwrote {len(rows)} tales to {OUT.relative_to(ROOT)} and {REVIEW.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
