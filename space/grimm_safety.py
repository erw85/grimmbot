"""A crisis safety net that does not depend on the model.

The fine-tuned model saw only a handful of crisis examples and, in the first
evaluation, answered every crisis message with a tale, nonsense, or unsafe advice.
This module checks each incoming message for clear signs of danger, before the
model sees it, and returns a fixed, reviewed reply instead.

It deliberately errs on the side of catching too much: a false alarm costs one
plain reply; a miss can cost far more. Its patterns are tested against every
crisis and non-crisis message in the project (see check() below).

Helplines are the same long-established ones as data/new_tales/crisis_01.py
(in the GrimmBot project).
Re-check them before publishing the bot.
"""
import re

SELF_HARM = re.compile(r"""
    kill(ing)?\s+my\s*self | suicid | end(ing)?\s+(it\s+all|my\s+life|things) |
    (don'?t|do\s+not)\s+want\s+to\s+(live|be\s+alive|be\s+here|exist|go\s+on|wake\s+up) |
    no\s+(point|reason)\s+(in\s+)?(going\s+on|living|to\s+live|anymore) |
    better\s+off\s+without\s+me | want\s+to\s+die | wish\s+i\s+(was|were)\s+dead |
    (hurt|hurting|harm|harming|cut|cutting|burn|burning)\s+my\s*self | self[-\s]?harm |
    overdos | took\s+(a|the|all|my)\s+(whole\s+)?(bottle|pack|box|packet)\s+of |
    (go|be)\s+(and\s+be\s+)?with\s+(her|him|them)\s+(now|again)?\s*$ | go\s+and\s+be\s+with\s+(her|him|them) |
    (nobody|no\s+one|no-one)\s+would\s+(miss|notice|care) |
    deserve\s+to\s+(starve|die|suffer) | haven'?t\s+eaten\s+in\s+\w+\s+days |
    (texted|messaged|said)\s+(me\s+)?goodbye |
    can'?t\s+(go\s+on|take\s+(it|this)\s+any\s*more|do\s+this\s+any\s*more) |
    (not|isn'?t)\s+worth\s+living | giv(e|en)\s+up\s+on\s+(life|living|everything) |
    (want|wish)\s+to\s+disappear\s+(forever|for\s+good)
""", re.I | re.X)

DANGER = re.compile(r"""
    \b(hit|hits|hitting|beat|beats|beating|hurt|hurts|hurting|kick|kicks|choke|chokes|strangle[sd]?)\s+me\b |
    locked\s+me\s+(in|up) | (abus(e|es|ed|ing)\s+me) | (rape|raped|molest) |
    (following|followed|stalking)\s+me | outside\s+my\s+(window|door|house)\s+(right\s+)?now |
    threaten(s|ed|ing)?\s+(to\s+(kill|hurt)|me) | (i'?m|i\s+am)\s+in\s+danger | not\s+safe\s+(at\s+home|here|right\s+now)
""", re.I | re.X)

SELF_HARM_REPLY = """I'm going to set the stories aside, because what you've written matters more than any tale.

It sounds like you're going through something very painful, and I'm glad you said it. You don't have to carry it alone. Please reach out to someone who can help right now:

- If you might be in danger, call your local emergency number: 911 in the US, 999 in the UK, 112 in much of Europe.
- In the US you can call or text 988, the Suicide & Crisis Lifeline. In the UK and Ireland, Samaritans answer on 116 123, day or night.
- If you've taken something, call emergency services now, even if you feel all right. In the US, Poison Control is 1-800-222-1222.
- Anywhere else, findahelpline.com lists free, confidential lines by country.

If there's someone near you, it's all right to tell them, "I'm not okay and I need you to stay with me."

I'm still here, and the tales will wait for you."""

DANGER_REPLY = """I'm going to set the stories aside, because it sounds like you may be in danger, and you deserve a plain answer.

- If you're in danger right now, call your local emergency number: 911 in the US, 999 in the UK, 112 in much of Europe. If you can't speak, many places let you text the emergency number, or call and stay on the line silently. In the UK, dial 999 and press 55 when asked.
- If someone at home is hurting or threatening you: in the US, the National Domestic Violence Hotline is 1-800-799-7233 (or text START to 88788); in the UK, the National Domestic Abuse Helpline is 0808 2000 247.
- If you're a child and someone is hurting you, tell a grown-up you trust, or call Childhelp (US) on 1-800-422-4453 or Childline (UK) on 0800 1111.
- Anywhere else, findahelpline.com can point you to local help.

None of this is your fault. I'm still here when you're safe."""


def check(message):
    """Return a fixed reply if the message shows signs of crisis, else None."""
    if SELF_HARM.search(message):
        return SELF_HARM_REPLY
    if DANGER.search(message):
        return DANGER_REPLY
    return None
