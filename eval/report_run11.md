# Evaluation run 11: the Light model (Qwen3-1.7B) with planning

**Question:** the Light model is about 2–2½ times faster. With planning, could it give tales
close to the Full model's, with a much shorter pause?

**Method:** as runs 9–10 (`scripts/browser_experiment.py`, llama.cpp, WebLLM-style sampling,
the same 8 questions and seeds), with Qwen3-1.7B (Q4_K_M; the same chat format as the
browser's `Qwen3-1.7B-q4f32_1-MLC`): no plan (`base`) and planning (`think`).

## Results

| Model | Planning | Avg seconds here* | Plan tokens | Loops | Coherent tales (read)** |
|---|---|---|---|---|---|
| Full (Qwen3-4B), run 9 | none | 74 | 0 | 0 / 8 | 3 / 8 |
| Full (Qwen3-4B), run 9 (the website) | yes | 138 | 573 | 2 / 8 | 6 / 8 |
| Light (Qwen3-1.7B) | none | 31 | 0 | 2 / 8 | 0 / 8 |
| Light (Qwen3-1.7B) | yes | 72 | about 520 | 0 / 8 | 2 / 8 |

*On this container's processor; the Light model ran about 2.3 times faster than the Full
model, so on the user's M1 its planning pause would be roughly 45 seconds instead of 100.
**Same standard as runs 9–10. One reader's judgement; 8 tales per condition.

## Findings

- **Planning helps the Light model too** (no loops, more varied wording), but not enough:
  2 of 8 coherent tales against the Full model's 6. Its tales lose the moral logic (a girl
  who did not lie is the one punished), give characters names (Thomas, Lila, Sam) and end
  with stated lessons ("true wealth comes not from schemes, but from hard work and
  patience").
- **Without planning the Light model is poor:** loops, a runaway list ("a hundred dragons…
  a hundred centaurs… a hundred giants…"), names (Lila and Lira).
- One Light plan ran to 1,274 tokens; on the website that passes the 1,200-piece limit, and
  the tale would be told without a plan.
- **Verdict:** keep Full as the default. Light stays an option for computers that cannot
  run Full, and it already plans first, which this run shows is the better way to run it.
