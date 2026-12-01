#!/usr/bin/env python3
"""Restore paragraph breaks in the cleaned tales with the Claude API.

The OCR lost every paragraph break, so each tale is a single block of text. This
script splits each tale into numbered sentences and asks Claude only *which
sentences begin a new paragraph*. The model never rewrites the text, so the
wording cannot change; the result is also checked to be identical to the input
apart from whitespace.

Breaks are saved to data/paragraph_breaks.json (keyed by tale id, with a hash of
the text they were made for). scripts/clean_epub.py applies them on its next run.
The script can be re-run safely: tales that already have breaks for their
current text are skipped.

Usage:
    python scripts/paragraphize.py --dry-run          # check splitting, no API calls
    python scripts/paragraphize.py --ids 26 47        # a few tales first
    python scripts/paragraphize.py                    # all kept tales
Needs ANTHROPIC_API_KEY (or an `ant auth login` profile).
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parent.parent
TALES = ROOT / "data" / "tales.jsonl"
BREAKS = ROOT / "data" / "paragraph_breaks.json"

# A sentence ends at . ! or ?, plus any closing quotes, followed by a space and
# a capital letter, an opening quote, or a scene-break asterisk.
BOUNDARY_RE = re.compile(r"[.!?][\"'’”]*\s+(?=[\"'‘“]?[A-Z*])")

SYSTEM = """You restore paragraph breaks in fairy tales from Margaret Hunt's 1884 English translation of the Brothers Grimm. The scanned text lost all of its paragraph breaks; you decide where they were.

You receive a tale as numbered sentences. Return the numbers of the sentences that begin a new paragraph. Sentence 0 always begins one.

Follow the conventions of the printed book:
- Start a new paragraph when the speaker changes in dialogue. Narration that introduces or follows a speech ("said the wolf", "Then the King's daughter answered") stays in the same paragraph as that speech.
- Start a new paragraph at a change of scene, place or time ("Next morning…", "When the King came home…", "Meanwhile…"), and when the story moves to a new episode or a new task in a series of three.
- A verse or rhyme spoken by a character goes with the sentence that introduces it.
- "* * *" scene breaks and part headings such as "Second Story." begin their own paragraph, and so does the sentence after them.
- Typical narrative paragraphs run 2–6 sentences; a single line of dialogue can be its own paragraph. Do not break every sentence, and do not leave long stretches of narration unbroken."""


def normalize(text):
    return re.sub(r"\s+", " ", text).strip()


def text_hash(text):
    return hashlib.sha1(normalize(text).encode("utf-8")).hexdigest()[:16]


def split_units(text):
    """Split normalized text into sentence units (in order, losing only spaces)."""
    text = normalize(text)
    units, start = [], 0
    for m in BOUNDARY_RE.finditer(text):
        end = m.end()
        units.append(text[start:end].strip())
        start = end
    if start < len(text):
        units.append(text[start:].strip())
    return units


def apply_breaks(text, starts):
    """Rebuild text with a blank line before each unit index in `starts`."""
    units = split_units(text)
    starts = set(starts) | {0}
    paras, cur = [], []
    for i, u in enumerate(units):
        if i in starts and cur:
            paras.append(" ".join(cur))
            cur = []
        cur.append(u)
    if cur:
        paras.append(" ".join(cur))
    out = "\n\n".join(paras)
    if normalize(out) != normalize(text):
        raise ValueError("paragraphing changed the text")
    return out


def load_breaks():
    from llm import load_store
    return load_store(BREAKS)


SCHEMA = {
    "type": "object",
    "properties": {"paragraph_starts": {"type": "array", "items": {"type": "integer"}}},
    "required": ["paragraph_starts"],
    "additionalProperties": False,
}


def ask_claude(tale):
    from llm import structured_call
    units = split_units(tale["text"])
    numbered = "\n".join(f"[{i}] {u}" for i, u in enumerate(units))
    data, usage = structured_call(
        SYSTEM, f"Tale: {tale['title']}\nSentences: {len(units)}\n\n{numbered}", SCHEMA)
    starts = sorted({i for i in data["paragraph_starts"] if 0 <= i < len(units)} | {0})
    apply_breaks(tale["text"], starts)  # raises if the text would change
    return {"starts": starts}, usage


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids", nargs="*", help="only these tale ids")
    ap.add_argument("--include-excluded", action="store_true", help="also do excluded tales")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--dry-run", action="store_true", help="check splitting only, no API calls")
    ap.add_argument("--show", metavar="ID", help="print one tale with its saved paragraph breaks")
    args = ap.parse_args()

    tales = [json.loads(line) for line in TALES.open()]
    todo = [t for t in tales if (args.include_excluded or not t["excluded"])]
    if args.ids:
        todo = [t for t in todo if t["id"] in set(args.ids)]

    if args.show:
        tale = next(t for t in tales if t["id"] == args.show)
        entry = load_breaks()["tales"].get(args.show)
        if not entry or entry["sha"] != text_hash(tale["text"]):
            sys.exit(f"no current paragraph breaks for tale {args.show}")
        print(f"{tale['title']}\n\n{apply_breaks(tale['text'], entry['starts'])}")
        return

    if args.dry_run:
        n_units = [len(split_units(t["text"])) for t in todo]
        for t in todo:  # every 4th sentence, just to prove the round trip
            apply_breaks(t["text"], range(0, 10_000, 4))
        print(f"{len(todo)} tales, {sum(n_units)} sentences "
              f"(min {min(n_units)}, max {max(n_units)}); round trip OK")
        return

    from llm import run_per_tale
    run_per_tale(
        todo, ask_claude, BREAKS,
        sha_of=lambda t: text_hash(t["text"]),
        describe=lambda t, r: f"{len(r['starts']):3} paragraphs / {len(split_units(t['text']))} sentences",
        workers=args.workers,
    )

if __name__ == "__main__":
    main()
