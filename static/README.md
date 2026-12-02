---
title: GrimmBot
emoji: 🐺
colorFrom: gray
colorTo: red
sdk: static
app_file: index.html
pinned: false
license: apache-2.0
short_description: Answers any question with a Grimm-style fairy tale
---

# GrimmBot

Ask GrimmBot anything (a moral question, a problem, or a request for a story) and it
answers with a tale in the manner of the Brothers Grimm, where cruelty, greed and broken
promises are repaid, often harshly, and kindness to the lowly is rewarded.

A class project built from Margaret Hunt's 1884 English translation of the Grimms'
*Household Tales*.

## How it works

- **Runs in your browser.** The model ([Qwen3-4B](https://huggingface.co/mlc-ai/Qwen3-4B-q4f16_1-MLC),
  or [Qwen3-1.7B](https://huggingface.co/mlc-ai/Qwen3-1.7B-q4f16_1-MLC) for less powerful
  computers; Apache-2.0) is downloaded once and run on your computer's graphics chip with
  [WebLLM](https://github.com/mlc-ai/web-llm). Nothing you type is sent anywhere. Needs
  WebGPU: recent Chrome or Edge on a laptop or desktop, or Safari on a recent Mac.
- **No fine-tuning.** In testing, fine-tuning a model on the tales taught it the
  old-fashioned voice but broke its ability to tell a coherent story, so GrimmBot gives
  the model detailed storytelling instructions and two example tales instead.
- **Crisis safety net:** a message showing clear signs that someone is in danger or
  thinking of harming themselves gets a fixed reply with emergency numbers and helplines;
  the model is never asked.
- **Name guard:** if you name a real person ("my coworker Dave"), the model is told not
  to use the name, and the tale is checked before it is shown.
- **Loop guard:** stops a tale that starts repeating itself.

## Limits

- These are dark fairy tales, not advice.
- A small model: most tales hold together, but some wander, and the morality is often
  gentler than the Grimms'.
- The crisis safety net catches clear phrasings, not every way of saying something.

Source code and the full project history: see the GitHub repository.
