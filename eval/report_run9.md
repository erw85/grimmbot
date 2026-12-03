# Evaluation run 9: improving the browser version's tales

**Question:** the website's model (Qwen3-4B) writes weaker tales than the Mac app's
(Qwen3-4B-Instruct-2507): loops, scenes repeated word for word, characters changing roles,
endings that do not repay the wrong. Can settings, planning or the prompt help?

**Method:** `scripts/browser_experiment.py` runs the website's model (Qwen3-4B, Q4_K_M) with
llama.cpp in this container, builds the prompt with Qwen's own chat template (identical to
WebLLM's), and samples the way WebLLM does (temperature and top-p only; repetition penalty
1.05 over the reply's own tokens, no window). The loop guard is on. 8 questions per
condition, the same random seed per question across conditions. Automatic checks:
`scripts/analyze_run9.py` (`eval/report_run9_auto.md`); every tale was also read.

| Condition | What changed |
|---|---|
| base | The website now: prompt v3, temperature 0.8, top-p 0.9 |
| qwen | Test 1: Qwen's recommended settings WebLLM supports: temperature 0.7, top-p 0.8 (WebLLM has no top-k) |
| think | Test 2: thinking on: the model writes a private plan first (it would be hidden on the website) |
| prompt4 | Test 3: `prompting/system_prompt_fewshot_v4_browser.txt`: 250–400 words; "each of the three times brings something new… never repeat a sentence"; "keep track of who is who"; "one clear wrong or kindness, repaid"; no "a woman named…" |

## Results

| Condition | Stopped by loop guard | Avg words | Planning words | Distinct word pairs | Repeated sentences | Coherent tales (read)* | Rules broken |
|---|---|---|---|---|---|---|---|
| base | 0 / 8 | 376 | 0 | 0.68 | 4 | 3 / 8 | 1 tale with invented names (Mabel, Elowen); 1 scene repeated 9 times with one word changed, missed by the loop guard |
| qwen | 2 / 8 | 319 | 0 | 0.69 | 4 | (not better; 2 loops, 3 tales with names) | names |
| think | 2 / 8 | 338 | 475 | **0.77** | **0** | **6 / 8** | 1 stated moral at the end |
| prompt4 | 2 / 8 | 326 | 0 | 0.66 | 3 | 2 / 8 | 2 tales with a priest, a church or "sin" (the no-religion rule) |

*A tale counts as coherent when its characters keep their roles, its three trials differ,
and the ending repays the wrong or the kindness at its centre. One reader's judgement
(Claude's), 8 tales per condition: a small sample.

## Findings

- **Test 1, Qwen's settings: worse.** More loops (2 vs 0) and more invented names, with no
  gain in coherence. The website keeps temperature 0.8 and top-p 0.9.
- **Test 2, planning first: the clearest improvement in the tales themselves.** The plans
  are sensible (who the characters are, three different trials, how the ending repays the
  wrong), and the tales follow them: 6 of 8 coherent against 3 of 8, no repeated sentences,
  the most varied wording. Examples: the jealous neighbour who tries three times to steal
  and is killed by the animals he covets; three liars, each punished in a way that fits; a
  little grey man's three gifts. Costs: the plan averages 475 words (about 600 tokens), so
  the tale starts later (on this container, 138 s per tale against 74 s; on a visitor's
  graphics chip roughly half a minute to a minute more); 2 of 8 tales still ran away at the
  end (the miller repeating his three scenes; a "married a rich man… had a son…" chain),
  both stopped by the loop guard; and plan plus tale must fit the model's 4,096-token
  window with the 1,500-token prompt.
- **Test 3, the adjusted prompt: worse.** More loops (2 vs 0), fewer coherent tales, and the
  no-religion rule broken twice. Adding more rules seems to dilute the ones that matter
  for this smaller model; "never repeat a sentence" did not stop repetition.
- **Loop guard gap:** a scene repeated with one word changed each time ("a basket of
  peaches… plums… figs…") escapes the 50-word exact-repeat check.
