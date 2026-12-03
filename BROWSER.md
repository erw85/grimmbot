# The browser version: what we tried

GrimmBot's website (**https://erw85.github.io/grimmbot/**) runs the storyteller inside each
visitor's own browser. This page records every problem we met with it and everything we
tried, in order, with the results. The full working notes are in [PLAN.md](PLAN.md).

## How it works

- **Model:** Qwen3-4B ("Full") or Qwen3-1.7B ("Light"), by Alibaba's Qwen team (Apache-2.0),
  in the browser-ready builds made by the MLC team (`mlc-ai/Qwen3-4B-q4f32_1-MLC`,
  `mlc-ai/Qwen3-1.7B-q4f32_1-MLC`): weights compressed to 4 bits, calculations in 32-bit
  numbers. The model is used as it is, with no fine-tuning.
- **Engine:** [WebLLM](https://github.com/mlc-ai/web-llm) 0.2.88, which runs the model on
  the visitor's graphics chip through WebGPU. Nothing a visitor types leaves their computer.
- **Behaviour:** the same as the Mac app, from the same files: the system prompt
  (`space/system_prompt.txt`) and two example tales (`space/examples.json`) are put in front
  of every question; a crisis safety net answers danger signs with helplines before the
  model is asked; a name guard keeps real people's names out of tales; a loop guard stops
  tales that repeat themselves. On the website the model also **plans each tale privately
  before telling it** (Qwen3's "thinking", hidden from the visitor; see run 9).
  `scripts/build_static.py` copies all of this into
  `static/grimm_data.js`, and `static/grimm.js` applies it in JavaScript (tested to agree
  with the Python version on 286 messages and 220 texts).
- **Why not the Mac's model:** the Mac app uses Qwen3-4B-Instruct-2507, a newer and stronger
  update. It has no official browser build, so the website uses the original Qwen3-4B, which
  writes weaker tales.

## Where it was published

1. **Hugging Face, Gradio Space:** refused ("402 Payment Required"): running the Python app
   as a Space needs a paid PRO subscription.
2. **Hugging Face, static Space (free):** worked, with this browser version. The first live
   tests there found the bugs below.
3. **GitHub Pages (free, current):** we decided GitHub Pages was the better option: the code
   and the website live in one place, updates need no Terminal steps, and there is no second
   account. The site is the `gh-pages` branch, built from `static/` by
   `scripts/publish_pages.sh`. The Hugging Face account has since been deleted.

## Problems found and what we tried

| # | Problem (seen by) | What we tried | Result |
|---|---|---|---|
| 1 | Tales began with `<think>` `</think>` (live test) | Found that WebLLM, with thinking switched off, streams Qwen3's empty "think" block back. `withoutThinking()` in `grimm.js` hides it. | Fixed |
| 2 | Whole tales in lowercase (live test) | Guess 1: the repetition penalty, which WebLLM counts over the whole reply. Removed it. | Wrong guess: the next tale was lowercase from the first word |
| 3 | Lowercase from the first word (live test) | Checked WebLLM's own settings for the model (ordinary), and rebuilt WebLLM's exact prompt from its code: identical, character for character, to Qwen's official format. Ran the same model and prompt with llama.cpp: 3 of 3 tales correctly capitalised. | Cause narrowed to how the browser runs the model |
| 4 | Lowercase, meanwhile | `fixCasing()`: when a tale has almost no capitals, the page puts them back (sentence and paragraph starts, "I", speech after "said,", names the tale gives). Changes none of the 244 real and new tales. | Helped, as a repair |
| 5 | Lowercase, the cause | Tried the 32-bit build of the model (`?f32`) instead of the 16-bit one (q4f16). | **Fixed**: capitals correct throughout. Qwen models produce very large values inside the network, which 16-bit numbers cannot hold. The 32-bit build is now the default (same download; about 4.3 GB of memory for Full instead of 3.4 GB). |
| 6 | A tale repeated a paragraph three times before the loop guard stopped it (live test) | The first copy differed by one word, so a 50-word passage was only seen twice. Checked the 244 real and new tales: none repeats a 50-word passage even twice. The guard now stops at the second time (Mac app too). | Fixed |
| 7 | Tales still looped and muddled (live test, 32-bit) | Tested 3 settings on 8 questions with the same model (llama.cpp): no penalty, a presence penalty of 0.5, a repetition penalty of 1.05. | Repetition penalty 1.05 adopted: loops fell from 3 of 8 tales to 0 of 8, wording more varied, capitals unaffected. Did not fix the muddled plots. |
| 8 | Muddled plots (characters change roles, scenes repeat without going anywhere) | Evaluation run 9, below: Qwen's recommended settings, letting the model plan first, a prompt tuned for this model. | Planning first helped most; the other two made things worse |
| 9 | Muddled plots | Adopted planning first: thinking on, the plan hidden behind "…the storyteller is planning the tale…" with a timer. A plan that runs past 1,200 pieces is abandoned and the tale is told without one; plan and tale share a 2,400-token limit. | In use since 2026-12-03 |
| 10 | A scene repeated with one word changed each time ("a basket of peaches… plums… figs…") escaped the loop guard (run 9) | New check in the loop guard: a sentence of 10+ words that comes back 5 times, identical or with one word changed, stops the tale. Tuned on the 244 real and new tales: the Fisherman's rhyme comes back 4 times and the Juniper Tree's song 7 times, so 5 catches the loop while tripping on one real tale (the Juniper Tree's song). Mac app too. | Fixed; the run 9 loop is caught at its fifth repeat |

## Evaluation run 9: improving the tales

Tested without a browser: the website's model (Qwen3-4B) in llama.cpp, with WebLLM's
exact prompt and its way of sampling, 8 questions per condition. Full report:
[eval/report_run9.md](eval/report_run9.md); the tales are in `eval/outputs_run9/`.

| Test | What we tried | Loops | Coherent tales | Verdict |
|---|---|---|---|---|
| Current website | Temperature 0.8, top-p 0.9, repetition penalty 1.05 | 0 / 8 | 3 / 8 | Baseline |
| 1. Qwen's recommended settings | Temperature 0.7, top-p 0.8 (WebLLM has no top-k) | 2 / 8 | no better | Worse: not adopted |
| 2. Plan before writing | Thinking on: the model sketches the plot privately first | 2 / 8 | **6 / 8** | Much better tales, but the tale starts later (a plan of about 475 words). **Adopted.** |
| 3. A prompt for this model | Shorter tales; rules against repeated scenes and role changes | 2 / 8 | 2 / 8 | Worse, and broke the no-religion rule twice: not adopted |

Also found: a scene repeated with one word changed each time slipped past the loop guard,
which only caught exact repeats. The guard now catches it (problem 10 above).

## Evaluation run 10: a shorter planning pause

On the user's M1 Mac the planning pause was **100 seconds** (plans average about 570 tokens,
at about 6 tokens a second). Full report: [eval/report_run10.md](eval/report_run10.md).

| What we tried | Planning pause (est.) | Coherent tales | Verdict |
|---|---|---|---|
| Planning, as on the website | about 100 s (measured) | 6 / 8 | Best tales, long wait |
| Ask for a brief plan | about 90 s | 4 / 8 | The model ignores the request |
| A separate short plan (at most six lines), then the tale | about 17 s | 3 / 8 | Fast, but tales no better than with no plan |
| No plan | 0 s | 3 / 8 | Fast, weaker tales |

Shorter tales would cut the total time but hardly the wait people notice: at this speed
the tale appears about as fast as people read it.

**Decision (2026-12-03):** keep the long plan: better tales are worth the wait. The page now
tells visitors the tale often takes a minute or two to begin. A progress bar shows how far the
plan has got ("has just begun", "is about halfway", "is nearly done", then "the tale is
being written"), filling towards the average plan length (about 600 pieces).

## Evaluation run 11: the Light model with planning

The Light model (Qwen3-1.7B) is about 2.3 times faster, so its planning pause on an 8 GB M1
would be roughly 45 seconds instead of 100. Full report: [eval/report_run11.md](eval/report_run11.md).

| Model | Planning | Loops | Coherent tales |
|---|---|---|---|
| Full | yes (the website) | 2 / 8 | 6 / 8 |
| Light | none | 2 / 8 | 0 / 8 |
| Light | yes | 0 / 8 | 2 / 8 |

Planning helps the Light model, but its tales still lose the moral logic, name their
characters and state lessons. **Verdict:** Full stays the default; Light remains for
computers that cannot run Full, and it plans first too.

## Not tried (yet)

- **The Mac's stronger model in the browser** (Qwen3-4B-Instruct-2507). Copies of its
  weights converted for WebLLM exist, uploaded by other people, but the official model
  library (the graphics-chip code) is built for the older model and has a setting that is
  wrong for the newer one (`rope_theta` 1,000,000 instead of 5,000,000). It would need its
  own library, built with the free MLC tools, and the weights would have to come from
  someone else's upload, which could disappear.
- **Bigger models** such as Qwen3-8B: they need more memory than an 8 GB Mac or most
  laptops have.
