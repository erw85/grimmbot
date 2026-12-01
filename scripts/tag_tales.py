#!/usr/bin/env python3
"""Step 3: tag each kept tale with its tone, darkness and moral, using the Claude API.

The tags are used to balance the training set, to give context when writing
prompts for each tale (step 4), to pick a varied held-out evaluation set (step 6),
and as a second check on the exclusion rules (`divine_actor`).

Results go to data/tale_tags.json (keyed by tale id, with a hash of the text, so
re-runs only redo tales whose text changed).

Usage:
    python scripts/tag_tales.py --ids 26 47     # a few tales first
    python scripts/tag_tales.py                 # all kept tales
    python scripts/tag_tales.py --stats         # summarize saved tags, no API calls
Needs ANTHROPIC_API_KEY.
"""
import argparse
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from paragraphize import text_hash  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
TALES = ROOT / "data" / "tales.jsonl"
TAGS = ROOT / "data" / "tale_tags.json"

TONES = ["dark", "wonder", "cautionary", "comic", "trickster", "fable"]
# The moral rules from PLAN.md section 1.3.
RULES = {
    "cruelty_returns": "Cruelty returns on the cruel, often in the form they used or the punishment they decreed.",
    "kindness_repaid": "Kindness to the lowly (beggars, old women, animals, dwarfs) is repaid; they are often powers in disguise.",
    "promise_binds": "A promise binds, even one made carelessly.",
    "forbidden_costs": "Forbidden doors and forbidden questions cost dearly.",
    "greed_envy_ruin": "Greed and envy ruin those who imitate the hero for gain.",
    "humble_win": "The humble, the youngest, the simpleton win; the proud fall.",
    "innocent_endure": "The innocent may suffer terribly but endure, and are rewarded in the end.",
    "cleverness_wins": "Cleverness beats strength; cunning tricksters sometimes go unpunished.",
    "other": "A moral not covered above.",
    "none": "No real moral (nonsense tale, joke, riddle).",
}

SYSTEM = f"""You catalogue tales from the Brothers Grimm (Margaret Hunt's 1884 translation) for a project that fine-tunes a storytelling model on their dark moral logic. Read the tale and fill in every field.

Fields:
- summary: two or three plain sentences: who, what happens, how it ends.
- tone: the main register. dark = cruelty, death or horror drive the story; wonder = enchantment and quest; cautionary = a warning tale about one fault; comic = numskull or farce; trickster = a cunning character outwits others; fable = animals acting out a lesson.
- darkness: 0 = none; 1 = peril or comic beatings; 2 = death or serious harm told plainly; 3 = grisly (mutilation, cannibalism, burning or other cruel execution, torture).
- moral_rules: every rule that clearly drives the tale (usually 1–3), from this list:
{chr(10).join(f'  {k}: {v}' for k, v in RULES.items())}
- moral: the tale's lesson as one sentence in the tale's own spirit, not softened.
- wrongdoers_fate: what happens to the wicked, in a few words; empty string if no one is punished.
- archetypes: the stock characters, in lowercase (e.g. "youngest son", "stepmother", "old woman in the wood").
- divine_actor: true only if God, Christ, the Virgin Mary, a saint or an angel acts in the plot. Passing mentions (prayers, "God be with you", a church wedding) are false. The Devil does not count."""

SCHEMA = {
    "type": "object",
    "properties": {
        "summary": {"type": "string"},
        "tone": {"type": "string", "enum": TONES},
        "darkness": {"type": "integer", "enum": [0, 1, 2, 3]},
        "moral_rules": {"type": "array", "items": {"type": "string", "enum": list(RULES)}},
        "moral": {"type": "string"},
        "wrongdoers_fate": {"type": "string"},
        "archetypes": {"type": "array", "items": {"type": "string"}},
        "divine_actor": {"type": "boolean"},
    },
    "required": ["summary", "tone", "darkness", "moral_rules", "moral",
                 "wrongdoers_fate", "archetypes", "divine_actor"],
    "additionalProperties": False,
}


def ask_claude(tale):
    from llm import structured_call
    return structured_call(SYSTEM, f"Tale {tale['id']}: {tale['title']}\n\n{tale['text']}",
                           SCHEMA, effort="medium")


def stats(tales):
    from llm import load_store
    tags = load_store(TAGS)["tales"]
    kept = [t for t in tales if not t["excluded"]]
    done = [tags[t["id"]] for t in kept if t["id"] in tags]
    print(f"tagged {len(done)} of {len(kept)} kept tales")
    if not done:
        return
    print("tone:", dict(Counter(d["tone"] for d in done).most_common()))
    print("darkness:", dict(sorted(Counter(d["darkness"] for d in done).items())))
    print("moral rules:", dict(Counter(r for d in done for r in d["moral_rules"]).most_common()))
    flagged = [t["id"] + " " + t["title"] for t in kept if tags.get(t["id"], {}).get("divine_actor")]
    print("divine_actor (check against exclusion rules):", flagged or "none")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids", nargs="*", help="only these tale ids")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--stats", action="store_true", help="summarize saved tags, no API calls")
    args = ap.parse_args()

    tales = [json.loads(line) for line in TALES.open()]
    if args.stats:
        stats(tales)
        return
    todo = [t for t in tales if not t["excluded"]]
    if args.ids:
        todo = [t for t in todo if t["id"] in set(args.ids)]

    from llm import run_per_tale
    run_per_tale(
        todo, ask_claude, TAGS,
        sha_of=lambda t: text_hash(t["text"]),
        describe=lambda t, r: f"{r['tone']:10} darkness {r['darkness']}  {', '.join(r['moral_rules'])}",
        workers=args.workers,
    )
    stats(tales)


if __name__ == "__main__":
    main()
