// GrimmBot's behaviour in the browser: the same rules as space/grimm_core.py.
//   1. Crisis safety net: clear signs of danger get a fixed reply; the model is not asked.
//   2. The model tells a tale from the system prompt and two example exchanges.
//   3. Loop guard: stop if a long passage repeats, a sentence keeps coming back, or a list
//      runs away.
//   4. Name guard: if the message names a real person ("my coworker Dave"), the model is
//      told not to use the name, and the tale is checked before it is shown.
// The data (prompt, examples, patterns, replies, settings) comes from grimm_data.js,
// generated from the Python files by scripts/build_static.py.
import { DATA } from "./grimm_data.js";

const SELF_HARM = new RegExp(DATA.selfHarm, "im");
const DANGER = new RegExp(DATA.danger, "im");
const NAME_AFTER_RELATION = new RegExp(DATA.nameAfterRelation, "gi");

export function crisisReply(message) {
  if (SELF_HARM.test(message)) return DATA.selfHarmReply;
  if (DANGER.test(message)) return DATA.dangerReply;
  return null;
}

export function messagesFor(userMessage) {
  const msgs = [{ role: "system", content: DATA.systemPrompt }];
  for (const ex of DATA.examples) {
    msgs.push({ role: "user", content: ex.prompt }, { role: "assistant", content: ex.tale });
  }
  msgs.push({ role: "user", content: userMessage });
  return msgs;
}

function sentences(text) {
  return text.split(/(?<=[.!?])["”’']*\s+|\n+/).map((s) => s.toLowerCase().match(/[a-z']+/g) || []);
}

// One sentence of sameMinWords+ words coming back sameRepeats times, identical or with at
// most sameMaxDiff words changed ("a basket of peaches… plums… figs…").
function sameSentenceAgain(text) {
  const sents = sentences(text).filter((w) => w.length >= DATA.sameMinWords);
  for (const a of sents) {
    let alike = 0;
    for (const b of sents) {
      if (b.length !== a.length) continue;
      let diff = 0;
      for (let i = 0; i < a.length; i++) if (a[i] !== b[i]) diff++;
      if (diff <= DATA.sameMaxDiff) alike++;
    }
    if (alike >= DATA.sameRepeats) return true;
  }
  return false;
}

export function looping(text) {
  if (sameSentenceAgain(text)) return true;
  const words = text.toLowerCase().split(/\s+/).filter(Boolean);
  const tail = words.slice(-DATA.listWindow);
  let ands = 0;
  for (let i = 0; i + 1 < tail.length; i++) {
    if (tail[i] === "and" && ["the", "a", "an"].includes(tail[i + 1])) ands++;
  }
  if (ands >= DATA.listMax) return true;
  const seen = new Map();
  for (let i = 0; i + DATA.loopWords <= words.length; i++) {
    const key = words.slice(i, i + DATA.loopWords).join(" ");
    const n = (seen.get(key) || 0) + 1;
    if (n >= DATA.loopRepeats) return true;
    seen.set(key, n);
  }
  return false;
}

export function namesIn(message) {
  const names = new Set();
  for (const m of message.matchAll(NAME_AFTER_RELATION)) {
    const parts = m[1].split(/\s+/);
    const name = parts[parts.length - 1].replace(/\.$/, "");
    if (name[0] === name[0].toUpperCase() && name[0] !== name[0].toLowerCase()) names.add(name);
  }
  return [...names].sort();
}

// True when a reply has (almost) no capital letters: the browser model sometimes writes a
// whole tale in lowercase.
function allLowercase(text) {
  const letters = text.replace(/[^A-Za-z]/g, "");
  return letters.length > 0 && (letters.match(/[A-Z]/g) || []).length < letters.length / 200;
}

function nameRegex(n, flags) {
  return new RegExp("\\b" + n.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "\\b", flags);
}

// Names the tale uses. Normally only a capitalised "Dave" counts (so the name "Will" does not
// catch the word "will"); in an all-lowercase tale "dave" counts too.
function uses(names, text) {
  const flags = allLowercase(text) ? "i" : "";
  return names.filter((n) => nameRegex(n, flags).test(text));
}

async function generate(stream, messages, settings, onText) {
  let text = "";
  let looped = false;
  let n = 0;
  for await (const piece of stream(messages, settings)) {
    text += piece;
    if (onText) onText(piece);
    n++;
    if (n % 40 === 0 && looping(text)) { looped = true; break; }
  }
  return { text, looped };
}

// stream(messages, settings) must be an async generator yielding pieces of text.
export async function tell(userMessage, stream, settings = {}, onText = null) {
  const fixed = crisisReply(userMessage);
  if (fixed) {
    if (onText) onText(fixed);
    return { text: fixed, kind: "crisis", looped: false, renamed: [] };
  }
  const s = { ...DATA.defaults, ...settings };
  const names = namesIn(userMessage);
  if (names.length === 0) {
    const r = await generate(stream, messagesFor(userMessage), s, onText);
    return { ...r, kind: "tale", renamed: [] };
  }
  const note = `\n\n(Do not use the name ${names.join(", ")} anywhere in the tale; ` +
    "call that person by what they are instead.)";
  let r;
  for (let attempt = 0; attempt < 2; attempt++) {
    r = await generate(stream, messagesFor(userMessage + note), s, null);
    if (uses(names, r.text).length === 0) break;
  }
  let text = r.text;
  for (const n of uses(names, text)) text = text.replace(nameRegex(n, allLowercase(text) ? "gi" : "g"), "the fellow");
  if (onText) onText(text);
  return { text, kind: "tale", looped: r.looped, renamed: names };
}

// Qwen3 in WebLLM writes a "<think>…</think>" block before the reply: the plan when thinking
// is on, an empty block when it is off. This wrapper hides a leading think block (however the
// pieces are split) and passes the tale through unchanged. onPlanning(n), if given, is called
// with the number of planning pieces so far, and onPlanned(n) once the plan is finished. If the plan runs past maxPlanning pieces without
// ending, it stops reading and returns "overflow", so the caller can tell the tale without a
// plan; otherwise it returns "done".
export async function* withoutThinking(pieces, { maxPlanning = Infinity, onPlanning = null, onPlanned = null } = {}) {
  let buf = "";
  let started = false;
  let planning = 0;
  for await (const piece of pieces) {
    if (started) { yield piece; continue; }
    buf += piece;
    const lead = buf.replace(/^\s+/, "");
    if (lead.startsWith("<think>")) {
      const end = lead.indexOf("</think>");
      if (end === -1) {                              // still inside the plan
        planning++;
        if (onPlanning) onPlanning(planning);
        if (planning > maxPlanning) return "overflow";
        continue;
      }
      const rest = lead.slice(end + "</think>".length).replace(/^\s+/, "");
      started = true;
      if (onPlanned) onPlanned(planning);
      if (rest) yield rest;
    } else if ("<think>".startsWith(lead)) {
      continue;                                      // maybe the start of "<think>", wait
    } else {
      started = true;
      yield lead;
    }
  }
  if (!started) {
    const rest = buf.replace(/^\s*<think>[\s\S]*?(<\/think>|$)\s*/, "");
    if (rest) yield rest;
  }
  return "done";
}

// Display repair for tales written in lowercase: capitalise the start of the tale, of each
// paragraph, of each sentence and of speech after 'said, "', names the tale gives
// ("named lily"), and "i" on its own. A tale that has its capitals is left
// exactly as it is (the old translation writes "Ah! thou…" mid-sentence). After '!"' or '?"'
// the next word is left alone, because in these tales it is usually "said he".
const NOT_NAMES = new Set(["the", "a", "an", "him", "her", "his", "them", "it", "out", "to", "for",
  "upon", "on", "after", "back", "forth", "up", "down", "and", "in", "by", "so", "me", "us", "you",
  "thee", "thou", "aloud", "again", "together", "from", "at", "with", "into", "over", "away"]);

export function fixCasing(text) {
  if (!allLowercase(text)) return text;
  const up = (_, pre, ch) => pre + ch.toUpperCase();
  // Names the tale gives ("a girl named lily") are capitalised wherever they appear.
  for (const m of text.matchAll(/\b(?:named|called)\s+([a-z][a-z'-]{1,})/g)) {
    if (NOT_NAMES.has(m[1])) continue;
    const name = m[1][0].toUpperCase() + m[1].slice(1);
    text = text.replace(new RegExp("\\b" + m[1] + "\\b", "g"), name);
  }
  return text
    .replace(/(\b(?:said|says|saying|cried|crying|answered|asked|replied|called|shouted|whispered|whispering|spoke|sang|singing|thought)[,:]\s*["“])([a-z])/g, up)  // said, "Thou art…
    .replace(/^(\s*["'“‘(]*)([a-z])/, up)                         // start of the tale
    .replace(/(\n\s*["'“‘(]*)([a-z])/g, up)                       // start of a paragraph
    .replace(/((?<!\.)[.!?]\s+["'“‘(]*)([a-z])/g, up)               // after . ! ? (not "...")
    .replace(/((?<!\.)\.["'”’)]+\s+["'“‘(]*)([a-z])/g, up)          // after ." or .)
    .replace(/\bi(?=\b(?:'(?:m|ll|ve|d))?(?![\w'-]))/g, "I");     // i, i'm, i'll, i've, i'd
}
