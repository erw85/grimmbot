# Evaluation run 10: a shorter planning pause

**Question:** planning first (run 9) gave the best tales, but on the user's M1 Mac the
"planning" pause lasted **100 seconds**. Run 9's plans averaged 573 tokens, so the Mac plans
at about 5.7 tokens a second. At that speed the tale itself (about 400 tokens) streams at
about the pace people read, so the pause before the tale is what to shorten. Shorter tales
would cut total time but barely the felt wait.

**Method:** as run 9 (`scripts/browser_experiment.py`, the website's Qwen3-4B in llama.cpp,
WebLLM-style sampling, 8 questions, same seeds), two new conditions:

| Condition | What changed |
|---|---|
| thinkbrief | Thinking on, and the instructions ask for a brief plan "in a few short lines" |
| twostep | No thinking. A separate first request writes a plan of at most six lines (hard limit 160 tokens) from a short planning prompt; the tale request gets the plan attached to the question. A first version of the planning prompt gave example characters ("the miller, the youngest daughter, a little grey man") and the model put them in every plan; it was rewritten without examples and rerun (the first version's tales are not counted). |

## Results (compared with run 9)

| Condition | Plan tokens (avg) | Planning pause on the Mac (est.) | Loops | Coherent tales (read)* |
|---|---|---|---|---|
| No plan (run 9 base) | 0 | 0 s | 0 / 8 | 3 / 8 |
| Thinking (run 9, the website now) | 573 | about 100 s (measured) | 2 / 8 | 6 / 8 |
| thinkbrief | 510 | about 90 s | 1 / 8 | 4 / 8 |
| twostep | 95 | about 17 s, plus reading the instructions a second time | 1 / 8 | 3 / 8 |

*Same standard as run 9: characters keep their roles, the trials differ, the ending repays
the wrong or kindness. One reader's judgement; 8 tales per condition.

## Findings

- **Asking for a brief plan does not work:** the model's thinking ignores length requests
  (plans 259–778 tokens, only 11% shorter on average). Its tales were good when they worked
  (the jealous neighbour swallowed by the garden's roots), but no better than run 9.
- **A separate short plan is fast but does not help the tales:** the plans are short and
  on topic, but generic ("2. The kindness at the centre of the tale"), and the tales fall
  back to no-plan quality, and softer: a liar rewarded by the king, a ghost tale that loses
  its thread, stated lessons ("he had learned that kindness is more than money"). The tales
  also copied the plan's first line as their opening sentence.
- **What makes planning work is the long plan itself:** the model's thinking weighs
  options and works out the three trials before writing. There is no way found here to get
  that benefit in much less time with this model.
- One two-step tale came out entirely in lowercase in llama.cpp, so the lowercase habit is
  not only the 16-bit browser build; the page's capitals repair covers it.
