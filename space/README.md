---
title: GrimmBot
emoji: 🐺
colorFrom: gray
colorTo: red
sdk: gradio
sdk_version: 6.32.0
app_file: app.py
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

- **Model:** [Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507)
  (Apache-2.0), run here with llama.cpp from
  [unsloth's GGUF](https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-GGUF) (Q4_K_M).
  It is used **as is**: in testing, fine-tuning it on the tales taught it the old-fashioned
  voice but broke its ability to tell a coherent story, so GrimmBot instead gives the
  model detailed storytelling instructions (`system_prompt.txt`) and two example tales
  (`examples.json`).
- **Crisis safety net** (`grimm_safety.py`): a message showing clear signs that someone is
  in danger or thinking of harming themselves gets a fixed reply with emergency numbers
  and helplines; the model is never asked.
- **Name guard** (`grimm_core.py`): if you name a real person ("my coworker Dave"), the
  model is told not to use the name, and the tale is checked before it is shown, so it
  never punishes a real, named person. (Such tales appear all at once rather than word
  by word.)
- **Loop guard:** stops a tale that starts repeating itself.

## Limits

- These are dark fairy tales, not advice.
- A 4-billion-parameter model: most tales hold together, but some wander, and the
  morality is often gentler than the Grimms'.
- On Hugging Face's free hardware a tale takes a few minutes to write.
- The crisis safety net catches clear phrasings, not every way of saying something.
