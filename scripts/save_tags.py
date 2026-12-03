#!/usr/bin/env python3
"""Merge hand-written tale tags into data/tale_tags.json.

Tags written in a working session (instead of through the paid API) are kept in
small Python files of the form

    TAGS = {"26": (tone, darkness, rules, moral, wrongdoers_fate, archetypes, summary[, divine_actor]), ...}

where `rules` use short codes (CR, KR, PB, FC, GE, HW, IE, CW, OT, NO). This
script validates them against the schema in tag_tales.py and saves them in the
same format the API route produces.

Usage:
    python scripts/save_tags.py path/to/tags_batch.py [more.py ...]
"""
import importlib.util
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from llm import load_store, save_store  # noqa: E402
from paragraphize import text_hash  # noqa: E402
from tag_tales import RULES, TAGS, TALES, TONES  # noqa: E402

CODES = {"CR": "cruelty_returns", "KR": "kindness_repaid", "PB": "promise_binds",
         "FC": "forbidden_costs", "GE": "greed_envy_ruin", "HW": "humble_win",
         "IE": "innocent_endure", "CW": "cleverness_wins", "OT": "other", "NO": "none"}
assert set(CODES.values()) == set(RULES)


def main():
    tales = {t["id"]: t for t in map(json.loads, TALES.open())}
    data = load_store(TAGS)
    n = 0
    for path in sys.argv[1:]:
        spec = importlib.util.spec_from_file_location("batch", path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        for tid, row in mod.TAGS.items():
            tone, darkness, rules, moral, fate, archetypes, summary, *rest = row
            t = tales[tid]
            assert not t["excluded"], f"{tid} is excluded"
            assert tone in TONES, (tid, tone)
            assert darkness in (0, 1, 2, 3), (tid, darkness)
            assert rules and all(r in CODES for r in rules), (tid, rules)
            assert summary and archetypes, tid
            data["tales"][tid] = {
                "sha": text_hash(t["text"]),
                "method": "manual",
                "summary": summary,
                "tone": tone,
                "darkness": darkness,
                "moral_rules": [CODES[r] for r in rules],
                "moral": moral,
                "wrongdoers_fate": fate,
                "archetypes": archetypes,
                "divine_actor": bool(rest[0]) if rest else False,
            }
            n += 1
    save_store(TAGS, data)
    kept = sum(not t["excluded"] for t in tales.values())
    print(f"saved {n} tags; {len(data['tales'])} of {kept} kept tales tagged")


if __name__ == "__main__":
    main()
