#!/usr/bin/env python3
"""Clean the OCR'd Grimm EPUB into one JSON record per tale.

Usage:
    python scripts/clean_epub.py [--epub grimm10ap.epub] [--out data/tales.jsonl]
                                 [--report data/ocr_report.md]

Reads the EPUB directly (no extraction needed). Steps:
  1. Load body pages in reading order.
  2. Strip the printed page number at the end of each page; remember when it was
     glued to a word fragment (a hyphen lost at a line break).
  3. Find tale headings ("N Title (German title)") and check that they run in sequence.
  4. Strip the running header (tale number + title in capitals) from each page.
  5. Join pages, rejoining words split across a page break.
  6. Fix known OCR errors (standalone "1" for "I", corrections table).
  7. Attach exclusion flags from data/exclusions.json and write JSONL.
  8. Write a report: heading problems and suspicious words for manual review.
"""
import argparse
import difflib
import html
import json
import re
import sys
import zipfile
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIRST_BODY_PAGE = 12          # page_12.html starts tale 1
LEGENDS_DIVIDER_PAGE = 639    # page holding only "Children's Legends"
PAGE_OFFSET = 11              # printed page number = file number - 11

# Digits as the OCR sometimes renders them in tale numbers ("U7" = 147).
OCR_DIGITS = str.maketrans({"I": "1", "l": "1", "U": "4", "O": "0", "o": "0"})


# ---------------------------------------------------------------- loading
def load_pages(epub_path):
    pages = {}
    with zipfile.ZipFile(epub_path) as z:
        for name in z.namelist():
            m = re.search(r"page_(\d+)\.html$", name)
            if m:
                raw = z.read(name).decode("utf-8")
                body = " ".join(re.findall(r"<p>(.*?)</p>", raw, re.S))
                text = html.unescape(re.sub(r"<[^>]+>", " ", body))
                pages[int(m.group(1))] = re.sub(r"\s+", " ", text).strip()
    return pages


def strip_page_number(text, page_no):
    """Remove the printed page number at the end. Returns (text, glued)."""
    printed = str(page_no - PAGE_OFFSET)
    m = re.search(r"(\S*?)([\dIl]{1,3})$", text)
    if m and m.group(2).translate(OCR_DIGITS) == printed:
        glued = bool(m.group(1)) and m.group(1)[-1].isalpha()
        return text[: m.start(2)].rstrip(), glued
    return text, False


# ---------------------------------------------------------------- headings
NUM = r"(?:[\dIlU]\s?){1,3}"   # tale number; the OCR may split or misread digits
# "N Title [alt title] (German title)" ending at the "(...)". The title must be
# mixed case, which tells it apart from the all-caps running header.
HEADING_TAIL_RE = re.compile(
    r"(?:^|\s)(" + NUM + r")\s+"
    r"([A-Z][^()\[\]]*?[a-z][^()\[\]]*?)\s*"
    r"(\[[^\]]{2,80}\]\s*)?$"
)


def parse_num(s):
    s = s.replace(" ", "").translate(OCR_DIGITS)
    return int(s) if s.isdigit() else None


def spaced(n):
    """Regex for number n as the OCR may print it ("111" -> "1 ?1 ?1")."""
    return r"\s?".join(re.escape(c) for c in str(n))


def find_headings(stream, section_count, report):
    """stream: list of (page_no, text). Returns list of heading dicts in order.

    Works back from every "(German title)": the heading is the closest
    "N Mixed-case title" before it. Its number must be the next expected one,
    or, if the OCR garbled it, the page's running header must carry that number.
    """
    headings = []
    for section, (lo, hi), count in section_count:
        expected = 1
        for page_no, text in stream:
            if not lo <= page_no <= hi:
                continue
            for pm in re.finditer(r"\(([^()]{2,100})\)", text):
                before = text[max(0, pm.start() - 220): pm.start()]
                base = max(0, pm.start() - 220)
                # Try every number token as a possible start; keep the latest
                # one that still forms a valid mixed-case title.
                best = None
                for nm in re.finditer(r"(?:^|\s)" + NUM + r"\s+(?=[A-Z])", before):
                    tm = HEADING_TAIL_RE.match(before, nm.start())
                    if tm:
                        best = tm
                if not best:
                    continue
                n = parse_num(best.group(1))
                header_says = re.search(r"(?:^|\s)" + spaced(expected) + r" [A-Z]{2,}", before)
                if n != expected and not header_says:
                    continue
                if n != expected:
                    report.append(f"- page {page_no}: heading number read as "
                                  f"`{best.group(1).strip()}`, taken as {expected}")
                headings.append({
                    "section": section, "num": expected, "page": page_no,
                    "start": base + best.start(1), "end": pm.end(),
                    "title": best.group(2).strip(),
                    "alt_title": (best.group(3) or "").strip(" []") or None,
                    "german_title": pm.group(1).strip(),
                })
                expected += 1
        if expected - 1 != count:
            report.append(f"- **{section}**: found {expected - 1} headings, expected {count}")
    return headings


# ---------------------------------------------------------------- headers
def letters(s):
    return re.sub(r"[^A-Z]", "", s.upper())


def strip_header(text, candidates):
    """Remove 'N TITLE IN CAPS' from the start of a page.

    candidates: titles the header could be (tale in progress, tale starting here).
    Returns (text, stripped: bool).
    """
    # Optional part label printed above the header ("B Second story"), then the
    # tale number (missing on some pages), then the title in capitals.
    m = re.match(r"\s*([A-C] (?:First|Second|Third) [Ss]tory\s+)?((?:[\dIlU]{1,3}\s){0,3})", text)
    label = m.group(1)
    rest = text[m.end():]
    tokens = rest.split(" ")
    run = []
    for tok in tokens:
        if re.search(r"[a-z]", tok) or not re.search(r"[A-Z]", tok):
            break
        run.append(tok)
    if not run:
        return text, False
    best = (0.0, 0)
    for cand in candidates:
        target = letters(cand)
        for k in range(1, len(run) + 1):
            ratio = difflib.SequenceMatcher(None, letters(" ".join(run[:k])), target).ratio()
            if ratio > best[0]:
                best = (ratio, k)
    if best[0] < (0.75 if m.group(2) else 0.9):
        return text, False
    body = " ".join(tokens[best[1]:]).lstrip()
    # In multi-part tales the running header also carries the part label, either
    # before or after the title. It is page furniture, so drop it; the real part
    # starts are marked again inside the text.
    body = re.sub(r"^[A-C] (?:First|Second|Third) [Ss]tory\b\.?\s*", "", body)
    return body, True


# ---------------------------------------------------------------- OCR fixes
def fix_ocr(text, corrections):
    # Standalone "1" used as the pronoun I: before a lowercase word or a contraction.
    text = re.sub(r"(?<![\w,.£$])1(?=\s+[a-z]|'(?:ll|ve|m|d)\b)", "I", text)
    # Numbers in the prose are written out, so any other standalone "1" is "I"
    # ("am 1!", "as 1,").
    text = re.sub(r"(?<![\w£$])1(?![\w])", "I", text)
    # Scene breaks: rows of asterisks scanned as "* * ^ * *" or "•k -k i< -k".
    text = re.sub(r"(?:(?<=\s)|^)(?:[*^]|[•-]k|i<)(?:\s+(?:[*^]|[•-]k|i<)){2,}(?=\s|$)", " * * * ", text)
    text = re.sub(r"(?<=\s)\^(?=[A-Z])", "", text)                  # "^From" -> "From"
    # Comma read as a full stop before a name being addressed:
    # "Whither away so early. Little Red-Cap?" -> "early, Little Red-Cap?"
    text = re.sub(r"(?<=[a-z])\. ((?:[A-Z][\w'-]*)(?: [A-Z][\w'-]*){0,2}[?!])", r", \1", text)
    for wrong, right in corrections.items():
        text = re.sub(r"(?<!\w)" + re.escape(wrong) + r"(?!\w)", right, text)
    # Part markers in multi-part tales: "B Second story" -> "Second Story."
    text = re.sub(r"\b[A-C] (First|Second|Third) [Ss]tory\b\.?", r"\1 Story.", text)
    text = re.sub(r"\s+([,;:.!?])(?=\s|$)", r"\1", text)   # "word ," -> "word,"
    text = re.sub(r"(\w) '(s|ll|ve|re|d|t)\b", r"\1'\2", text)  # "mother 's" -> "mother's"
    return re.sub(r"\s+", " ", text).strip()


def fix_german(title):
    # The OCR renders ü as "ii"; German words almost never contain a real "ii".
    # (ä and ö were read as plain a and o and cannot be restored automatically.)
    return title.replace("ii", "ü").replace("Ii", "Ü")


# ---------------------------------------------------------------- dictionary fixes
WORD_RE = re.compile(r"[A-Za-z][A-Za-z'-]*[A-Za-z]|[A-Za-z]")


def zipf(w):
    from wordfreq import zipf_frequency
    return zipf_frequency(w.lower(), "en")


def known(w, threshold=2.0):
    return all(zipf(p) >= threshold for p in re.split(r"[-']", w) if p)


def archaic_verb(w):
    """thou askest / he sleepeth / thou sayst: archaic forms of a known verb."""
    lw = w.lower()
    for suf, add in (("est", ""), ("est", "e"), ("eth", ""), ("eth", "e"), ("st", ""), ("dst", ""), ("edst", "")):
        if lw.endswith(suf) and len(lw) > len(suf) + 2:
            stem = lw[: -len(suf)] + add
            if zipf(stem) >= 2.5 or (stem[-1] == stem[-2] and zipf(stem[:-1]) >= 2.5):
                return True
    return False


def dictionary_fixes(tales):
    """Corpus-wide OCR fixes that are checked against an English dictionary.

    - "li" read as "H"  (Hfted -> lifted, httle -> little)
    - "ll" read as "U"  (wiUingly -> willingly)
    - "'ll" read as "Tl" (weTl -> we'll)
    - hyphen lost at a line end (weddingfeast -> wedding-feast), restored only
      when the hyphenated form appears elsewhere in the corpus.
    Only words that are not themselves English words are changed.
    Returns {wrong: right}.
    """
    counts = Counter(w for t in tales for w in WORD_RE.findall(t["text"]))
    hyphenated = {w.lower(): w for w in counts if "-" in w}
    fixes = {}
    for w in counts:
        if known(w) or archaic_verb(w):
            continue
        cand = None
        if re.search(r"[HUT]", w[1:]) or (w[0] == "H" and len(w) > 2 and w[1:].islower()):
            c = re.sub(r"Tl\b", "'ll", w)
            c = c[0] + c[1:].replace("H", "li").replace("U", "ll")
            if w[0] == "H" and w[1:].islower() and not known(c, 1.0):
                c = "li" + c[1:]
            # Accept a real (even rare) word, or a form the corpus itself uses (names).
            if c != w and (known(c, 1.0) or counts.get(c, 0) >= 2):
                cand = c
        if not cand and "-" not in w and len(w) >= 6:
            for i in range(3, len(w) - 2):
                h = hyphenated.get((w[:i] + "-" + w[i:]).lower())
                if h:
                    cand = w[0] + h[1:]
                    break
        if cand:
            fixes[w] = cand
    return fixes


def apply_fixes(text, fixes):
    if not fixes:
        return text
    pat = re.compile(r"(?<![\w'-])(" + "|".join(map(re.escape, sorted(fixes, key=len, reverse=True))) + r")(?![\w'-])")
    return pat.sub(lambda m: fixes[m.group(1)], text)


# ---------------------------------------------------------------- suspects
def suspicious_words(tales):
    """Words that look like OCR errors, with a little context, for manual review."""
    counts = Counter()
    where = {}
    for t in tales:
        for m in WORD_RE.finditer(t["text"]):
            w = m.group()
            counts[w] += 1
            if w not in where:
                s = t["text"][max(0, m.start() - 35): m.end() + 35]
                where[w] = (t["id"], s.replace("|", "/").replace("`", "'"))
    lines = []
    for w, c in sorted(counts.items()):
        ocr_shape = bool(re.search(r"[a-z][A-Z]", w))      # capital inside a word
        if not ocr_shape and c > 2:
            continue
        if known(w, 1.0) or archaic_verb(w):
            continue
        if not ocr_shape and w[0].isupper():               # probably a name
            continue
        tid, ctx = where[w]
        lines.append(f"| `{w}` | {c} | {tid} | …{ctx}… |")
    return lines


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--epub", default=ROOT / "grimm10ap.epub")
    ap.add_argument("--out", default=ROOT / "data" / "tales.jsonl")
    ap.add_argument("--report", default=ROOT / "data" / "ocr_report.md")
    ap.add_argument("--corrections", default=ROOT / "data" / "ocr_corrections.json")
    ap.add_argument("--exclusions", default=ROOT / "data" / "exclusions.json")
    args = ap.parse_args()

    corr_file = json.loads(Path(args.corrections).read_text()) if Path(args.corrections).exists() else {}
    corrections = corr_file.get("words", {})
    title_fixes = corr_file.get("titles", {})
    german_fixes = corr_file.get("german_titles", {})
    splits = corr_file.get("splits", [])
    report = []

    pages = load_pages(args.epub)
    last = max(pages)
    stream, glued = [], {}
    for n in range(FIRST_BODY_PAGE, last + 1):
        if n == LEGENDS_DIVIDER_PAGE:
            continue
        text, g = strip_page_number(pages[n], n)
        stream.append((n, text))
        glued[n] = g

    sections = [("tales", (FIRST_BODY_PAGE, LEGENDS_DIVIDER_PAGE - 1), 200),
                ("legends", (LEGENDS_DIVIDER_PAGE + 1, last), 10)]
    headings = find_headings(stream, sections, report)

    # Strip running headers, using the tale in progress / starting on each page.
    by_page = {}
    for h in headings:
        by_page.setdefault(h["page"], []).append(h)
    current = None
    cleaned = {}
    for n, text in stream:
        here = by_page.get(n, [])
        cands = []
        if current:
            cands.append(current["title"])
        if here:
            cands.append(here[0]["title"])
        if n == LEGENDS_DIVIDER_PAGE + 1:
            cands = [here[0]["title"]] if here else cands
        new_text, ok = strip_header(text, cands)
        if not ok and n > FIRST_BODY_PAGE:
            report.append(f"- page {n}: no running header stripped: `{text[:60]}…`")
        shift = len(text) - len(new_text)
        for h in here:
            h["start"] -= shift
            h["end"] -= shift
        cleaned[n] = new_text
        if here:
            current = here[-1]

    # Join pages into one stream, keeping offsets of headings.
    full, offsets = "", {}
    prev_glued = False
    for n, _ in stream:
        sep = "" if prev_glued else " "
        offsets[n] = len(full) + len(sep)
        full += sep + cleaned[n]
        prev_glued = glued[n]

    exclusions = json.loads(Path(args.exclusions).read_text())
    excluded = {}
    for e in exclusions["excluded"]:
        if e["id"] == "L1-L10":
            for i in range(1, 11):
                excluded[f"L{i}"] = e["reason"]
        else:
            excluded[e["id"]] = e["reason"]

    tales = []
    for i, h in enumerate(headings):
        start = offsets[h["page"]] + max(h["end"], 0)
        if i + 1 < len(headings):
            nxt = headings[i + 1]
            end = offsets[nxt["page"]] + max(nxt["start"], 0)
        else:
            end = len(full)
        tid = ("L" if h["section"] == "legends" else "") + str(h["num"])
        raw = full[start:end]
        parts = [(tid, h["title"], h["alt_title"], h["german_title"], raw)]
        # Tales the book prints under a shared number (e.g. 151 and 151*).
        for sp in splits:
            if sp["from"] == tid:
                m = re.search(sp["marker"], raw)
                if not m:
                    report.append(f"- split marker for {sp['id']} not found in tale {tid}")
                    continue
                parts = [(tid, h["title"], h["alt_title"], h["german_title"], raw[:m.start()]),
                         (sp["id"], sp["title"], None, sp["german_title"], raw[m.end():])]
        for pid, ptitle, palt, pgerman, ptext in parts:
            text = fix_ocr(ptext, corrections)
            tales.append({
                "id": pid,
                "section": h["section"],
                "num": h["num"],
                "title": title_fixes.get(pid, ptitle),
                "alt_title": palt,
                "german_title": german_fixes.get(pid, fix_german(pgerman)),
                "text": text,
                "words": len(text.split()),
                "excluded": pid in excluded,
                "exclusion_reason": excluded.get(pid),
            })

    # Corpus-wide dictionary-checked fixes (needs wordfreq).
    auto = dictionary_fixes(tales)
    auto = {w: c for w, c in auto.items() if w not in corrections}
    for t in tales:
        t["text"] = apply_fixes(t["text"], auto)
        t["words"] = len(t["text"].split())

    # Paragraph breaks restored by scripts/paragraphize.py, if available. Each
    # entry carries a hash of the text it was made for; stale entries are skipped.
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from paragraphize import BREAKS, apply_breaks, text_hash
    para = json.loads(BREAKS.read_text())["tales"] if BREAKS.exists() else {}
    n_para, stale = 0, []
    for t in tales:
        entry = para.get(t["id"])
        if not entry:
            continue
        if entry["sha"] != text_hash(t["text"]):
            stale.append(t["id"])
            continue
        t["text"] = apply_breaks(t["text"], entry["starts"])
        n_para += 1
    if stale:
        report.append(f"- paragraph breaks out of date (text changed) for: {', '.join(stale)}; "
                      "re-run scripts/paragraphize.py")

    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    with open(args.out, "w") as f:
        for t in tales:
            f.write(json.dumps(t, ensure_ascii=False) + "\n")

    words = sorted(t["words"] for t in tales)
    shortest = sorted(tales, key=lambda t: t["words"])[:5]
    lines = [
        "# OCR cleaning report",
        "",
        "Generated by `scripts/clean_epub.py`; do not edit by hand.",
        "",
        f"- Tales written: **{len(tales)}** ({sum(not t['excluded'] for t in tales)} kept, "
        f"{sum(t['excluded'] for t in tales)} excluded)",
        f"- Words: total {sum(words):,}, median {words[len(words)//2]:,}, max {words[-1]:,}",
        f"- Paragraph breaks applied: {n_para} tales"
        + ("" if n_para else " (run `scripts/paragraphize.py`)"),
        "- Shortest: " + ", ".join(f"{t['id']} {t['title']} ({t['words']})" for t in shortest),
        "",
        "## Structural problems",
        "",
        *(report or ["None."]),
        "",
        f"## Automatic dictionary fixes ({len(auto)})",
        "",
        "`li`→`H`, `ll`→`U` and lost-hyphen repairs, applied everywhere in the corpus.",
        "",
        ", ".join(f"`{w}`→`{c}`" for w, c in sorted(auto.items())) or "None.",
        "",
        "## Suspicious words",
        "",
        "Words that look like OCR errors: not in the dictionary and rare in the corpus, or",
        "with a capital inside the word. Add real errors to `data/ocr_corrections.json`",
        "under `words` (`\"wrong\": \"right\"`) and re-run. Archaic verb forms (askest,",
        "sleepeth) and capitalised names are not listed.",
        "",
        "| word | count | tale | context |",
        "|---|---|---|---|",
        *suspicious_words(tales),
    ]
    Path(args.report).write_text("\n".join(lines) + "\n")
    print(f"wrote {len(tales)} tales to {args.out}; report at {args.report}", file=sys.stderr)


if __name__ == "__main__":
    main()
