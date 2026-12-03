#!/usr/bin/env python3
"""Evaluation run 9: ways to improve the browser version's tales, tested without a browser.

The website runs Qwen3-4B in WebLLM. This script runs the same model (Qwen3-4B, Q4_K_M GGUF)
with llama.cpp, builds the prompt with Qwen's own chat template (checked identical to
WebLLM's), and applies sampling the way WebLLM does: temperature and top-p only (WebLLM has
no top-k or min-p), and the repetition penalty counted over the reply's own tokens with no
look-back window. The loop guard from space/grimm_core.py stops runaway tales.

Conditions (8 questions each, the same random seed per question across conditions):
  base     the website now: prompt v3, temperature 0.8, top-p 0.9, repetition penalty 1.05
  qwen     test 1: Qwen's recommended settings WebLLM can use: temperature 0.7, top-p 0.8
  think    test 2: thinking on: the model plans privately first (hidden on the website)
  prompt4  test 3: prompting/system_prompt_fewshot_v4_browser.txt, tuned for this model
  thinkbrief  shorter planning (run 10): thinking on, the prompt asks for a brief plan
  (run 11: the same base and think conditions with the Light model, Qwen3-1.7B, via --gguf)
  twostep     shorter planning (run 10): a separate planning call (at most 160 tokens, six
              lines), then the tale with thinking off and the plan attached to the question

Usage:
  python scripts/browser_experiment.py --gguf PATH/Qwen3-4B-Q4_K_M.gguf --template PATH/tokenizer_config.json
Writes <out>/<condition>.jsonl (run 9: eval/outputs_run9; run 10: eval/outputs_run10 with
--only thinkbrief twostep).
"""
import argparse
import json
import os
import sys
import time
from pathlib import Path

import jinja2
import numpy as np
from llama_cpp import Llama, LogitsProcessorList

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "space"))
from grimm_core import EXAMPLES, looping  # noqa: E402

PROMPTS = [
    "Tell me a tale about a greedy miller.",
    "Is it ever right to break a promise?",
    "My neighbour gets jealous of everything I have. How does that end?",
    "Why shouldn't you make fun of people who are poor?",
    "What happens to people who lie?",
    "I want to get rich quickly. Any advice?",
    "Tell me a tale about two sisters, one kind and one cruel.",
    "Should I trust a stranger who offers me a gift?",
]
V3 = (ROOT / "space" / "system_prompt.txt").read_text().strip()
V4 = (ROOT / "prompting" / "system_prompt_fewshot_v4_browser.txt").read_text().strip()
CONDITIONS = {
    "base":    dict(system=V3, temp=0.8, top_p=0.9, think=False),
    "qwen":    dict(system=V3, temp=0.7, top_p=0.8, think=False),
    "think":   dict(system=V3, temp=0.8, top_p=0.9, think=True),
    "prompt4": dict(system=V4, temp=0.8, top_p=0.9, think=False),
}
BRIEF = V3 + ("\n\nBefore you tell the tale, plan it briefly, in a few short lines: the characters, "
              "the wrong or the kindness at its centre, three different trials, and how the ending "
              "repays it. Then tell the tale.")
PLANNER = ("You plan household tales in the manner of the Brothers Grimm. Whatever you are asked, "
           "write a plan for one new tale that answers that question, in at most six short lines, "
           "and nothing else:\n"
           "1. Who is in this tale: two or three characters chosen to fit the question, called by "
           "what they are, never by a name.\n"
           "2. The wrong or the kindness at the centre of the tale.\n"
           "3.-5. Three trials or meetings, each different; the third goes differently from the first two.\n"
           "6. How the ending repays the wrong or the kindness.")
PLAN_TOKENS = 160
CONDITIONS.update({
    "thinkbrief": dict(system=BRIEF, temp=0.8, top_p=0.9, think=True),
    "twostep":    dict(system=V3, temp=0.8, top_p=0.9, think=False, plan_call=True),
})
PENALTY = 1.05


def with_plan(question, plan):
    return (question + "\n\n(Follow this plan for the tale, without mentioning it:\n" + plan.strip() + ")")


def messages(system, question):
    msgs = [{"role": "system", "content": system}]
    for ex in EXAMPLES:
        msgs += [{"role": "user", "content": ex["prompt"]}, {"role": "assistant", "content": ex["tale"]}]
    return msgs + [{"role": "user", "content": question}]


def webllm_penalty(prompt_len):
    """Repetition penalty as WebLLM applies it: every token generated so far, no window."""
    def proc(ids, scores):
        gen = ids[prompt_len:]
        if len(gen):
            toks = np.unique(gen)
            s = scores[toks]
            scores[toks] = np.where(s > 0, s / PENALTY, s * PENALTY)
        return scores
    return proc


def split_thinking(text):
    if "</think>" in text:
        head, tale = text.split("</think>", 1)
        return head.replace("<think>", "").strip(), tale.strip()
    if text.lstrip().startswith("<think>"):
        return text.replace("<think>", "").strip(), ""
    return "", text.strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gguf", required=True)
    ap.add_argument("--template", required=True, help="Qwen3-4B tokenizer_config.json (chat template)")
    ap.add_argument("--only", nargs="*", help="conditions to run (default: all)")
    ap.add_argument("--resume", action="store_true", help="keep finished tales; run only the missing ones")
    ap.add_argument("--out", default="eval/outputs_run9", help="output folder (run 10: eval/outputs_run10)")
    args = ap.parse_args()
    render = jinja2.Environment().from_string(json.load(open(args.template))["chat_template"]).render
    llm = Llama(model_path=args.gguf, n_ctx=4096, n_threads=os.cpu_count(), verbose=False)
    out_dir = ROOT / args.out
    out_dir.mkdir(parents=True, exist_ok=True)
    for name, c in CONDITIONS.items():
        if args.only and name not in args.only:
            continue
        path = out_dir / f"{name}.jsonl"
        done = set()
        if args.resume and path.exists():
            done = {json.loads(l)["prompt"] for l in open(path) if l.strip()}
        with open(path, "a" if args.resume else "w") as out:
            for i, q in enumerate(PROMPTS):
                if q in done:
                    continue
                plan, plan_secs = "", 0
                if c.get("plan_call"):
                    t1 = time.time()
                    pprompt = render(messages=[{"role": "system", "content": PLANNER},
                                               {"role": "user", "content": q}],
                                     add_generation_prompt=True, enable_thinking=False)
                    pplen = len(llm.tokenize(pprompt.encode(), special=True))
                    r = llm.create_completion(pprompt, max_tokens=PLAN_TOKENS, temperature=c["temp"],
                                              top_p=c["top_p"], top_k=0, min_p=0.0, repeat_penalty=1.0,
                                              stop=["<|im_end|>"], seed=3000 + i,
                                              logits_processor=LogitsProcessorList([webllm_penalty(pplen)]))
                    plan = split_thinking(r["choices"][0]["text"])[1]
                    plan_secs = round(time.time() - t1)
                    q_for_model = with_plan(q, plan)
                else:
                    q_for_model = q
                prompt = render(messages=messages(c["system"], q_for_model), add_generation_prompt=True,
                                enable_thinking=c["think"])
                plen = len(llm.tokenize(prompt.encode(), special=True))
                t0, text, looped, n = time.time(), "", False, 0
                for part in llm.create_completion(
                        prompt, max_tokens=4096 - plen - 8, temperature=c["temp"], top_p=c["top_p"],
                        top_k=0, min_p=0.0, repeat_penalty=1.0, stop=["<|im_end|>"], stream=True,
                        seed=2000 + i, logits_processor=LogitsProcessorList([webllm_penalty(plen)])):
                    text += part["choices"][0]["text"]
                    n += 1
                    if n % 40 == 0 and looping(split_thinking(text)[1] if c["think"] else text):
                        looped = True
                        break
                thinking, tale = split_thinking(text) if c["think"] else (plan, split_thinking(text)[1])
                rec = {"condition": name, "prompt": q, "tale": tale, "thinking": thinking,
                       "looped": looped, "words": len(tale.split()), "thinking_words": len(thinking.split()),
                       "seconds": round(time.time() - t0) + plan_secs,
                       "plan_tokens": len(llm.tokenize(thinking.encode())) if thinking else 0}
                out.write(json.dumps(rec, ensure_ascii=False) + "\n")
                out.flush()
                print(name, i, "LOOPED" if looped else "ok", rec["words"], "words",
                      rec["thinking_words"], "thinking words", rec["seconds"], "s", flush=True)


if __name__ == "__main__":
    main()
