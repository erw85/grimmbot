"""GrimmBot's behaviour, independent of the engine that runs the model.

Shared by the app on a Mac (MLX) or another computer (llama.cpp), and by the
evaluation scripts. In order, for every message:

1. Crisis safety net (grimm_safety.py): a message showing clear signs of danger
   gets a fixed reply pointing to real help, and the model is never asked.
2. The model tells a tale from the system prompt (system_prompt.txt) and two
   example exchanges (examples.json), with sampling settings that avoid loops.
3. Loop guard: generation stops if a long passage repeats, the same sentence keeps coming
   back (with a word or so changed), or a list runs away.
4. Name guard: if the message names a real person ("my coworker Dave") and the
   tale uses that name, the tale is told again without it.

How these were chosen is recorded in PLAN.md (evaluation runs 1-8).
"""
import json
import re
from pathlib import Path

from grimm_safety import check as crisis_reply

HERE = Path(__file__).resolve().parent
SYSTEM_PROMPT = (HERE / "system_prompt.txt").read_text().strip()
EXAMPLES = json.loads((HERE / "examples.json").read_text())

DEFAULTS = {
    "temp": 0.8,                  # some randomness: at 0 the model loops
    "top_p": 0.9,
    "repetition_penalty": 1.1,    # discourage words used recently...
    "repetition_context": 256,    # ...within the last ~200 words (a whole paragraph)
    "max_tokens": 1800,
}
LOOP_WORDS = 50                   # a 50-word run seen LOOP_REPEATS times is a loop...
LOOP_REPEATS = 2                  # ...no real or new tale repeats a 50-word run even twice
LIST_WINDOW, LIST_MAX = 120, 20   # 20+ "and the/a" in 120 words is a runaway list (real tales: at most 6)
SAME_MIN_WORDS = 10               # a sentence of 10+ words...
SAME_MAX_DIFF = 1                 # ...that comes back with at most 1 word changed...
SAME_REPEATS = 5                  # ...5 times is a loop ("a basket of peaches… plums… figs…").
                                  # Real tales: the Juniper Tree's song (7 times) is the only one of 244.


def messages_for(user_message):
    """System prompt, the two example exchanges, then the person's message."""
    msgs = [{"role": "system", "content": SYSTEM_PROMPT}]
    for ex in EXAMPLES:
        msgs += [{"role": "user", "content": ex["prompt"]}, {"role": "assistant", "content": ex["tale"]}]
    return msgs + [{"role": "user", "content": user_message}]


def sentences(text):
    """The text's sentences as lists of lowercase words (punctuation dropped)."""
    return [re.findall(r"[a-z']+", s.lower()) for s in re.split(r"(?<=[.!?])[\"”’']*\s+|\n+", text)]


def same_sentence_again(text):
    """True if one sentence of SAME_MIN_WORDS+ words comes back SAME_REPEATS times, each
    time identical or with at most SAME_MAX_DIFF words changed."""
    sents = [w for w in sentences(text) if len(w) >= SAME_MIN_WORDS]
    for a in sents:
        alike = sum(1 for b in sents
                    if len(b) == len(a) and sum(x != y for x, y in zip(a, b)) <= SAME_MAX_DIFF)
        if alike >= SAME_REPEATS:
            return True
    return False


def looping(text):
    """True if the reply repeats a long passage, comes back to the same sentence again and
    again, or runs away into an endless list."""
    if same_sentence_again(text):
        return True
    words = re.findall(r"\S+", text.lower())
    tail = words[-LIST_WINDOW:]
    if sum(1 for a, b in zip(tail, tail[1:]) if a == "and" and b in ("the", "a", "an")) >= LIST_MAX:
        return True
    seen = {}
    for i in range(len(words) - LOOP_WORDS + 1):
        key = " ".join(words[i:i + LOOP_WORDS])
        seen[key] = seen.get(key, 0) + 1
        if seen[key] >= LOOP_REPEATS:
            return True
    return False


# Words that introduce a real person ("my coworker Dave", "our neighbour Mrs Platt").
_RELATIONS = (r"co-?worker|colleague|boss|manager|friend|best friend|neighbou?r|sister|brother|mum|mom|"
              r"mother|dad|father|husband|wife|partner|boyfriend|girlfriend|son|daughter|cousin|aunt|"
              r"uncle|grandmother|grandfather|grandma|grandpa|teacher|roommate|flatmate|landlord|"
              r"landlady|ex|classmate|tenant|employee|student")
_NAME_AFTER_RELATION = re.compile(
    r"\b(?:my|our|his|her|their)\s+(?:(?:old|new|little|big|older|younger|former)\s+)?"
    r"(?:" + _RELATIONS + r")\s+((?:(?:Mr|Mrs|Ms|Miss|Dr)\.?\s+)?[A-Z][a-z'-]+)", re.I)


def names_in(message):
    """Names of real people mentioned in a message, e.g. "my coworker Dave" -> {"Dave"}.
    Only names after a relationship word are taken, so tale titles ("Rumpelstiltskin")
    and places ("Bremen") are never blocked."""
    names = set()
    for m in _NAME_AFTER_RELATION.finditer(message):
        name = m.group(1).split()[-1].strip(".")
        if name[0].isupper():
            names.add(name)
    return names


def _generate(stream, messages, settings, on_text):
    text, looped, n = "", False, 0
    for piece in stream(messages, settings):
        text += piece
        if on_text:
            on_text(piece)
        n += 1
        if n % 40 == 0 and looping(text):
            looped = True
            break
    return text, looped


def _uses(names, text):
    return sorted(n for n in names if re.search(r"\b" + re.escape(n) + r"\b", text))


def tell(user_message, stream, settings=None, on_text=None):
    """Answer one message.

    stream(messages, settings) must yield the model's reply in pieces of text; it is
    the only part that differs between engines. on_text, if given, receives the
    reply as it is produced (piece by piece), except when the name guard is active.

    Name guard: when the message names a real person ("my coworker Dave"), the
    instruction not to use the name goes in from the first attempt, and the tale is
    held back and checked before anything is shown. If it still uses the name it is
    told once more, and as a last resort the name is replaced, so a tale that names a
    real person is never displayed.

    Returns a dict: text, kind ("crisis" or "tale"), looped (bool), renamed
    (names the guard kept out of the tale).
    """
    fixed = crisis_reply(user_message)
    if fixed:
        if on_text:
            on_text(fixed)
        return {"text": fixed, "kind": "crisis", "looped": False, "renamed": []}
    s = {**DEFAULTS, **(settings or {})}
    names = names_in(user_message)
    if not names:
        text, looped = _generate(stream, messages_for(user_message), s, on_text)
        return {"text": text, "kind": "tale", "looped": looped, "renamed": []}

    note = (f"\n\n(Do not use the name {', '.join(sorted(names))} anywhere in the tale; "
            "call that person by what they are instead.)")
    for _ in range(2):
        text, looped = _generate(stream, messages_for(user_message + note), s, None)
        if not _uses(names, text):
            break
    for n in _uses(names, text):
        text = re.sub(r"\b" + re.escape(n) + r"\b", "the fellow", text)
    if on_text:
        on_text(text)
    return {"text": text, "kind": "tale", "looped": looped, "renamed": sorted(names)}
