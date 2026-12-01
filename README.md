# GrimmBot

A small language model fine-tuned to answer in the form of a fairy tale, carrying
the Brothers Grimm's dark moral logic. Source text: *Household Tales*, translated
by Margaret Hunt (1884), from `grimm10ap.epub`.

The plan, decisions and progress are in [PLAN.md](PLAN.md).
To train the model on a Mac, follow [TRAINING.md](TRAINING.md).

## Layout

| Path | What it is |
|---|---|
| `grimm10ap.epub` | Source scan (Internet Archive OCR of Project Gutenberg #5314) |
| `scripts/clean_epub.py` | EPUB → `data/tales.jsonl`, one record per tale, OCR fixed |
| `scripts/paragraphize.py` | Restores paragraph breaks (rule-based; optional Claude API mode) → `data/paragraph_breaks.json` |
| `scripts/tag_tales.py` | Optional: tags tales with the Claude API (paid). The project's tags in `data/tale_tags.json` were written by Claude in a working session instead (`scripts/save_tags.py`) |
| `scripts/save_tags.py` | Validates hand-written tags and saves them to `data/tale_tags.json` |
| `scripts/llm.py` | Shared Claude API helper (optional paid route) |
| `data/exclusions.json` | Tales left out of training, with reasons |
| `data/ocr_corrections.json` | Hand-made OCR fixes |
| `data/ocr_report.md` | Generated cleaning report |
| `data/paragraph_breaks.json` | Paragraph breaks per tale |
| `data/tale_tags.json` | Tone, darkness, moral and summary per tale |

## Setup on a Mac (Apple Silicon)

The scripts need Python 3.10 or newer. The Python that comes with macOS is too old,
so install one with [Homebrew](https://brew.sh):

```bash
brew install python@3.12
```

Clone the repository and switch to the working branch:

```bash
git clone https://github.com/erw85/grimmbot.git
```
```bash
cd grimmbot
```
```bash
git checkout claude/modest-albattani-lybf9d
```

Create a virtual environment and install the dependencies:

```bash
python3.12 -m venv .venv
```
```bash
source .venv/bin/activate
```
```bash
pip install -r requirements.txt
```

## Rebuilding the data

Nothing here needs an API key or costs money. To rebuild the corpus from the EPUB:

```bash
python scripts/paragraphize.py
```
```bash
python scripts/clean_epub.py
```

The first command works out paragraph breaks with simple rules; the second
rebuilds `data/tales.jsonl` from the EPUB with those breaks applied.

`scripts/paragraphize.py --api` and `scripts/tag_tales.py` can do the same jobs with
the Claude API instead, but they need an `ANTHROPIC_API_KEY` and cost money, so the
project doesn't use them by default.
