#!/usr/bin/env python3
"""Restore paragraph breaks in the cleaned tales.

The OCR lost every paragraph break, so each tale is a single block of text. This
script splits each tale into sentences and decides only *which sentences begin a
new paragraph*; the wording never changes, and the result is checked to be
identical to the input apart from whitespace.

Two methods:
  rules (default, free): breaks at a change of speaker, where narration resumes
      after dialogue, at scene markers ("* * *", "Second Story."), and at
      time/scene transitions ("Then", "Next morning", ...) once a paragraph has
      grown long.
  --api: asks Claude which sentences start paragraphs (needs ANTHROPIC_API_KEY
      and costs a few dollars for the whole corpus).

Breaks are saved to data/paragraph_breaks.json (keyed by tale id, with a hash of
the text they were made for). scripts/clean_epub.py applies them on its next run.
The script can be re-run safely: tales that already have breaks for their
current text are skipped.

Usage:
    python scripts/paragraphize.py                    # all kept tales, rule-based
    python scripts/paragraphize.py --show 26          # print one tale with its breaks
    python scripts/paragraphize.py --api --ids 26 47  # Claude API instead of rules
    python scripts/paragraphize.py --dry-run          # check splitting only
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


# Words that open a new scene or a new step in the story.
TRANSITION_RE = re.compile(
    r"^(?:Then|When|Now|Next|After|At last|At length|Meanwhile|Once|One day|One evening|"
    r"One morning|In the (?:morning|evening|night)|On the (?:next|following|third|second)|"
    r"The next|The following|Soon|Some time|Not long|Early|Late|Presently|It happened|"
    r"It came to pass|Thereupon|So|But when|And when|And now|And so)\b")
SPEECH_START_RE = re.compile(r"^[\"'‘“]")
SECTION_RE = re.compile(r"^(?:\* \* \*|(?:First|Second|Third) Story\.)")
LONG_PARAGRAPH_WORDS = 80   # a transition after this many words starts a paragraph
MAX_PARAGRAPH_WORDS = 180    # never let narration run longer than this
HARD_LIMIT_WORDS = 230       # break even inside a long speech or a quote the OCR left open


def rule_breaks(text):
    """Rule-based paragraph starts (unit indices) for one tale."""
    units = split_units(text)
    starts = [0]
    prev_speech = '"' in units[0] if units else False
    para_words = len(units[0].split()) if units else 0
    in_quote = (units[0].count('"') % 2 == 1) if units else False   # speech running on
    for i in range(1, len(units)):
        u = units[i]
        words = len(u.split())
        is_speech = '"' in u
        prev_section = bool(SECTION_RE.match(units[i - 1]))
        if in_quote and SPEECH_START_RE.match(u) and u.count('"') >= 2:
            # A complete new quotation while we thought a speech was still open:
            # the OCR dropped a closing quote. Resynchronise.
            in_quote = False
            brk = True
        elif para_words >= HARD_LIMIT_WORDS:
            brk = True                                   # safety net, even mid-speech
        elif in_quote:
            brk = False                                  # same speaker, still talking
        elif SECTION_RE.match(u) or prev_section:
            brk = True
        elif SPEECH_START_RE.match(u):
            brk = True                                   # a new line of dialogue
        elif prev_speech:
            brk = True                                   # narration resumes after dialogue
        elif TRANSITION_RE.match(u) and para_words >= LONG_PARAGRAPH_WORDS:
            brk = True
        elif para_words + words > MAX_PARAGRAPH_WORDS and para_words >= 60:
            brk = True
        else:
            brk = False
        if brk:
            starts.append(i)
            para_words = 0
        para_words += words
        prev_speech = is_speech
        if u.count('"') % 2 == 1:
            in_quote = not in_quote
    return starts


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
    return {"method": "api", "starts": starts}, usage


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids", nargs="*", help="only these tale ids")
    ap.add_argument("--include-excluded", action="store_true", help="also do excluded tales")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--dry-run", action="store_true", help="check splitting only, no API calls")
    ap.add_argument("--api", action="store_true", help="use the Claude API instead of the rules")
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

    if not args.api:
        from llm import load_store, save_store
        data = load_store(BREAKS)
        for t in todo:
            data["tales"][t["id"]] = {"sha": text_hash(t["text"]), "method": "rules",
                                      "starts": rule_breaks(t["text"])}
        save_store(BREAKS, data)
        paras = [len(data["tales"][t["id"]]["starts"]) for t in todo]
        print(f"{len(todo)} tales, {sum(paras)} paragraphs "
              f"(about {sum(t['words'] for t in todo) // max(sum(paras), 1)} words each); "
              f"saved to {BREAKS.relative_to(ROOT)}", file=sys.stderr)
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
