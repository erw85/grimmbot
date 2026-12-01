# GrimmBot

A small language model fine-tuned to answer in the form of a fairy tale, carrying
the Brothers Grimm's dark moral logic. Source text: *Household Tales*, translated
by Margaret Hunt (1884), from `grimm10ap.epub`.

The plan, decisions and progress are in [PLAN.md](PLAN.md).

## Layout

| Path | What it is |
|---|---|
| `grimm10ap.epub` | Source scan (Internet Archive OCR of Project Gutenberg #5314) |
| `scripts/clean_epub.py` | EPUB → `data/tales.jsonl`, one record per tale, OCR fixed |
| `scripts/paragraphize.py` | Restores paragraph breaks with the Claude API → `data/paragraph_breaks.json` |
| `scripts/tag_tales.py` | Tags tone, darkness and moral per tale with the Claude API → `data/tale_tags.json` |
| `scripts/llm.py` | Shared Claude API helper |
| `data/exclusions.json` | Tales left out of training, with reasons |
| `data/ocr_corrections.json` | Hand-made OCR fixes |
| `data/ocr_report.md` | Generated cleaning report |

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

Set your Anthropic API key for this terminal session (create one at
console.anthropic.com; don't commit it):

```bash
export ANTHROPIC_API_KEY="your key here"
```

## Running the data steps

1. **Trial run on two tales.** Paragraph them, then print one to check the result:

   ```bash
   python scripts/paragraphize.py --ids 26 47
   ```
   ```bash
   python scripts/paragraphize.py --show 26
   ```

   Tag the same two tales:

   ```bash
   python scripts/tag_tales.py --ids 26 47
   ```

2. **Full run.** Each script skips tales already done, so it is safe to stop and
   re-run. Each costs a few dollars of API usage.

   ```bash
   python scripts/paragraphize.py
   ```
   ```bash
   python scripts/tag_tales.py
   ```

3. **Rebuild the corpus** with the paragraph breaks applied:

   ```bash
   python scripts/clean_epub.py
   ```

4. **Commit and push the results** so they are in the repository:

   ```bash
   git add data/
   ```
   ```bash
   git commit -m "Add paragraph breaks and tale tags"
   ```
   ```bash
   git push
   ```

If a script stops with an error, it prints which tales failed; re-running it
retries only those.
