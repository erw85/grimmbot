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
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TALES = ROOT / "data" / "tales.jsonl"
BREAKS = ROOT / "data" / "paragraph_breaks.json"
MODEL = "claude-opus-5-5"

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
    if BREAKS.exists():
        return json.loads(BREAKS.read_text())
    return {"model": MODEL, "tales": {}}


def save_breaks(data):
    data["tales"] = dict(sorted(data["tales"].items(), key=lambda kv: (kv[0].startswith("L"), kv[0].zfill(5))))
    BREAKS.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")


def ask_claude(client, tale):
    units = split_units(tale["text"])
    numbered = "\n".join(f"[{i}] {u}" for i, u in enumerate(units))
    response = client.beta.messages.create(
        model=MODEL,
        max_tokens=16000,
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
        output_config={
            "effort": "low",
            "format": {
                "type": "json_schema",
                "schema": {
                    "type": "object",
                    "properties": {
                        "paragraph_starts": {"type": "array", "items": {"type": "integer"}},
                    },
                    "required": ["paragraph_starts"],
                    "additionalProperties": False,
                },
            },
        },
        system=SYSTEM,
        messages=[{
            "role": "user",
            "content": f"Tale: {tale['title']}\nSentences: {len(units)}\n\n{numbered}",
        }],
    )
    if response.stop_reason == "refusal":
        raise RuntimeError(f"refused: {getattr(response.stop_details, 'category', None)}")
    if response.stop_reason == "max_tokens":
        raise RuntimeError("hit max_tokens")
    text = next(b.text for b in response.content if b.type == "text")
    starts = sorted({i for i in json.loads(text)["paragraph_starts"] if 0 <= i < len(units)} | {0})
    apply_breaks(tale["text"], starts)  # raises if the text would change
    return starts, response.usage


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids", nargs="*", help="only these tale ids")
    ap.add_argument("--include-excluded", action="store_true", help="also do excluded tales")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--dry-run", action="store_true", help="check splitting only, no API calls")
    args = ap.parse_args()

    tales = [json.loads(line) for line in TALES.open()]
    todo = [t for t in tales if (args.include_excluded or not t["excluded"])]
    if args.ids:
        todo = [t for t in todo if t["id"] in set(args.ids)]

    if args.dry_run:
        n_units = [len(split_units(t["text"])) for t in todo]
        for t in todo:  # every 4th sentence, just to prove the round trip
            apply_breaks(t["text"], range(0, 10_000, 4))
        print(f"{len(todo)} tales, {sum(n_units)} sentences "
              f"(min {min(n_units)}, max {max(n_units)}); round trip OK")
        return

    import anthropic
    client = anthropic.Anthropic()
    data = load_breaks()
    todo = [t for t in todo if data["tales"].get(t["id"], {}).get("sha") != text_hash(t["text"])]
    print(f"{len(todo)} tales to paragraph", file=sys.stderr)

    lock = threading.Lock()
    totals = {"in": 0, "out": 0}
    failures = []
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        futures = {pool.submit(ask_claude, client, t): t for t in todo}
        for fut in as_completed(futures):
            t = futures[fut]
            try:
                starts, usage = fut.result()
            except Exception as e:  # keep going; report at the end
                failures.append((t["id"], repr(e)))
                print(f"  {t['id']:>5} FAILED: {e!r}", file=sys.stderr)
                continue
            with lock:
                data["tales"][t["id"]] = {"sha": text_hash(t["text"]), "starts": starts}
                save_breaks(data)
                totals["in"] += usage.input_tokens
                totals["out"] += usage.output_tokens
            n = len(split_units(t["text"]))
            print(f"  {t['id']:>5} {t['title'][:40]:40} {len(starts):3} paragraphs / {n} sentences", file=sys.stderr)

    print(f"done; tokens in {totals['in']:,}, out {totals['out']:,}; failures: {len(failures)}", file=sys.stderr)
    if failures:
        sys.exit(1)


if __name__ == "__main__":
    main()
