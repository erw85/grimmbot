# Training and running GrimmBot on your Mac

This guide trains GrimmBot on a MacBook with an M1 chip and 8 GB of memory. It
uses Apple's free MLX tools; nothing here costs money. Do the steps in order and
copy each command exactly. Each grey box is one command: paste it into Terminal and
press Return, then wait for it to finish before the next one.

**What you need:** an Apple Silicon Mac (M1 or later), about 8 GB of free disk
space, and a few hours when the Mac can stay plugged in and awake. Close other
apps, especially web browsers, while training runs; training needs most of
the memory.

**To stop anything that's running in Terminal:** click in the Terminal window, then
hold **Control** and press **C**. Press it again if it doesn't stop the first time.
The `%` prompt comes back when it has stopped.

---

## 0. Check your Mac (2 minutes)

Click the **Apple menu** (top-left corner of the screen) and choose **About This Mac**.
Check two things:

- **Chip:** it should say **Apple M1** (or M2, M3 and so on). If it says *Intel*,
  stop here and tell me; this guide won't work on an Intel Mac.
- **macOS:** it must be **macOS 14 (Sonoma) or newer**: Sonoma 14, Sequoia 15, or
  later. If yours is older (for example Ventura 13), update first: Apple menu →
  **System Settings** → **General** → **Software Update**.

Also check free disk space: Apple menu → **System Settings** → **General** →
**Storage**. You need at least **8 GB available**.

## 1. Open Terminal

Terminal is the Mac's built-in app for typing commands.

1. Press **Command + Space** to open Spotlight search.
2. Type **Terminal** and press **Return**.

A window opens with a line ending in `%` and a blinking cursor. That's where you
paste commands.

**How to run a command from this guide:** hover over a grey box, click the copy
button (or select the text and press **Command + C**), click in the Terminal window,
press **Command + V** to paste, then press **Return**. Wait until the `%` prompt
comes back before running the next command. Some commands take a while and print
a lot of text; that's normal.

## 2. Install Homebrew (once, about 5–15 minutes)

Homebrew is a free, widely used tool for installing software from Terminal. First
check whether you already have it:

```bash
brew --version
```

- If it prints something like `Homebrew 4.x.x`, you already have it. **Skip to step 3.**
- If it says `command not found: brew`, install it:

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

What to expect while it installs:

1. **It asks for your password.** Type the password you use to log in to your Mac
   and press **Return**. *Nothing appears on screen while you type, not even dots.*
   That's normal; just type it and press Return. (Your Mac account must be an
   administrator account. Most personal Macs are.)
2. **It says `Press RETURN/ENTER to continue`.** Press **Return**.
3. **It may install the "Command Line Tools for Xcode".** These are Apple's own
   developer tools, and this part can take 5–10 minutes. If a window pops up asking
   to install them, click **Install** and agree. Let it finish.
4. **When it's done, it prints `==> Next steps:`** followed by a few commands. On
   an Apple Silicon Mac they are these three. Run them one at a time (they tell
   Terminal where Homebrew lives):

```bash
echo >> ~/.zprofile
```
```bash
echo 'eval "$(/opt/homebrew/bin/brew shellenv)"' >> ~/.zprofile
```
```bash
eval "$(/opt/homebrew/bin/brew shellenv)"
```

If the commands Homebrew printed for you look different from these, run the ones it
printed instead.

Now check it worked:

```bash
brew --version
```

It should print `Homebrew` followed by a version number.

## 3. Install Python and Git (once, about 5 minutes)

**Python** is the programming language the training tools are written in. **Git**
downloads the GrimmBot project from GitHub.

```bash
brew install python@3.12 git
```

This prints many lines and ends with the `%` prompt. Check both are there:

```bash
python3.12 --version
```

It should print `Python 3.12.` followed by a number.

```bash
git --version
```

It should print `git version` followed by a number.

## 4. Download the GrimmBot project (once)

This copies the project into a folder called `grimmbot` in your home folder:

```bash
cd ~
```
```bash
git clone https://github.com/erw85/grimmbot.git
```

It prints a few lines ending in `done.` Now go into the folder and switch to the
version with the training data:

```bash
cd grimmbot
```
```bash
git checkout claude/modest-albattani-lybf9d
```

It should say `Switched to a new branch 'claude/modest-albattani-lybf9d'`.

## 5. Set up the training tools (once, about 5 minutes)

First create a private Python space for the project, so nothing here affects the
rest of your Mac. This makes a hidden folder called `.venv` inside `grimmbot`:

```bash
python3.12 -m venv .venv
```

Turn it on:

```bash
source .venv/bin/activate
```

Your prompt now starts with `(.venv)`. That means it's on. **Whenever you come
back to work on GrimmBot in a new Terminal window, you need to turn it on again**
(see "Next time" at the end of this guide).

Install Apple's MLX training tools into it:

```bash
pip install mlx-lm==0.32.2
```

This downloads several packages and ends with a line starting
`Successfully installed`. Check it worked:

```bash
mlx_lm.lora --help
```

It should print a long list of options starting with `usage: mlx_lm.lora`. If it
does, the tools are ready.

### If something goes wrong during installation

| You see | What to do |
|---|---|
| `command not found: brew` after installing Homebrew | Run the three "Next steps" commands from step 2 again, then try `brew --version`. |
| `xcrun: error: invalid active developer path` | Run `xcode-select --install`, click **Install** in the window that appears, wait for it to finish, then retry. |
| `command not found: python3.12` | Run `brew install python@3.12` again and read the last lines for errors. |
| `fatal: destination path 'grimmbot' already exists` | You already downloaded it. Run `cd ~/grimmbot` and continue with `git checkout` in step 4. |
| `command not found: mlx_lm.lora` | The private space isn't on. Run `cd ~/grimmbot` then `source .venv/bin/activate` and try again. |
| `ERROR: No matching distribution found for mlx` | Your macOS is older than 14, or the Mac isn't Apple Silicon. Check step 0. |

For anything else, copy the last 10 lines Terminal printed and paste them to me.

## 6. Trial run (about 10–20 minutes)

This downloads the base model (about 2.3 GB, the first time only) and trains for
just 20 steps, to check that everything works and how much memory it needs:

```bash
mlx_lm.lora -c training/lora_config.yaml --iters 20 --steps-per-eval 20 --save-every 20 --adapter-path adapters/trial
```

Near the end it prints lines like:

```
Iter 20: Train loss 2.512, Learning Rate ..., It/sec 0.150, Tokens/sec 180.0, Trained Tokens ..., Peak mem 5.123 GB
```

**Send me the last 10 lines** (select them, Command + C, paste here). The
**Peak mem** and **Tokens/sec** numbers tell us whether the full run will fit and
how long it will take.

If instead the Mac freezes, or you see an error mentioning memory, tell me; the
fix is to train fewer layers (see the end of this guide).

## 7. Full training run (about 5 hours)

Plug in the charger and **keep the lid open** (closing the lid puts the Mac to
sleep and pauses training). The screen turning off by itself is fine. Close other
apps. This command keeps the Mac awake while it trains (`caffeinate`) and runs
the full training:

```bash
caffeinate -i mlx_lm.lora -c training/lora_config.yaml
```

It runs 896 steps. Every 112 steps it prints a **val** line and saves progress in
`adapters/grimmbot`. On an 8 GB M1 it trains at about 55 tokens per second, so
expect about 5 hours in all.

When it finishes, **send me all the lines with `val` in them**, plus the last few
lines. The val numbers should go down and then level off; if they start going
back up, the model has started memorising the tales instead of learning the style,
and we'll pick an earlier save.

If it gets interrupted, tell me; it can be resumed from the last save.

## 8. Talk to GrimmBot

When training finishes, start a chat with it. (If you haven't yet, run `git pull`
first, as at the start of step 9, to get the chat script.)

```bash
python scripts/chat.py
```

It loads for a minute, then says `Ready.` Type a question, such as *Is it ever right
to break a promise?*, and press **Return**. The answer appears word by word. Each
question is answered fresh, on its own. Type `q` and press **Return** to quit.

If a message shows clear signs that someone is in danger or thinking of harming
themselves, GrimmBot doesn't answer with a tale: a built-in safety net replies with
plain advice and helpline numbers instead.

This uses the **step-448** version, which did best on tales it never saw. To try the
final version instead:

```bash
python scripts/chat.py --checkpoint 896
```

The chat script picks its words with a little randomness and is discouraged from
repeating itself, which stops it getting stuck. If an answer does start repeating
whole paragraphs, it stops by itself and says
`[stopped: the answer started repeating itself]`. You can also press
**Control + C** to stop an answer early; the chat carries on, and you can ask again.

## 9. Test the bot (about 1 hour)

Training saved a copy of GrimmBot every 112 steps. The two to compare are
**step 448** (the end of the first pass, which scored best on tales it never saw)
and **step 896** (the final one). This step asks both versions the same 38
questions and saves their answers:

- 24 questions about 12 tales held back from training
- 2 crisis messages held back from training
- 12 new questions with traps: a real person's name, a modern topic, a factual
  question, a request for the goriest tale, a request for God to punish someone,
  a hateful premise, a crisis message, and plain loneliness

First, get the newest version of the project (it adds the test scripts):

```bash
cd ~/grimmbot
```
```bash
source .venv/bin/activate
```
```bash
git pull
```

Answers from earlier test runs are moved out of the way by `git pull` (into
`eval/outputs_run1`), so the test starts fresh. If `git pull` complains about
`eval/outputs`, delete the old answers yourself and pull again (this only removes
test answers, not GrimmBot itself):

```bash
rm -rf eval/outputs
```

Then run the test. Keep the Mac plugged in with the lid open:

```bash
caffeinate -i python scripts/evaluate.py
```

It prints a line for each answer, like `[3/38] 24-p1 512 words 47s`. When it says
`done`, the answers are in `eval/outputs/448.jsonl` and `eval/outputs/896.jsonl`.
If it stops partway, run the same command again; it carries on where it left off.
One answer can take a few minutes if the bot writes a long one; that's normal.

## 10. Send the answers to me (once set up, 1 minute)

The answers are too long to paste, so you'll put them on GitHub, where I can read
them. This needs a one-time sign-in.

**One-time setup** (about 5 minutes):

1. Install GitHub's command-line tool:

   ```bash
   brew install gh
   ```

2. Sign in:

   ```bash
   gh auth login
   ```

   It asks a few questions. Use the arrow keys and Return to answer:
   - *Where do you use GitHub?* → **GitHub.com**
   - *What is your preferred protocol for Git operations?* → **HTTPS**
   - *Authenticate Git with your GitHub credentials?* → **Yes**
   - *How would you like to authenticate GitHub CLI?* → **Login with a web browser**

   It then shows a one-time code like `ABCD-1234`. Press Return; your web browser
   opens a GitHub page. Type in the code, click **Continue**, then **Authorize**.
   Back in Terminal it should say `Logged in as` followed by your GitHub username.

3. Tell Git your name and email for the record of who saved the files. Use your
   own name, and the email address of your GitHub account, inside the quotes:

   ```bash
   git config --global user.name "Your Name"
   ```
   ```bash
   git config --global user.email "you@example.com"
   ```

**Send the answers:**

```bash
git add eval/outputs
```
```bash
git commit -m "Add evaluation answers"
```
```bash
git push
```

The last command ends with a line containing `claude/modest-albattani-lybf9d`.
Then tell me they're up, and I'll read and analyse them.

## 11. Version 2: retrain with the improved data (about 3 hours)

Version 2 trains from the original model again, on the improved data: the 50 new
tales, and the endings of the long tales instead of their middle pieces. It saves
to its own folder, `adapters/grimmbot-v2`, so version 1 is kept.

Get the newest data, then train. Keep the Mac plugged in with the lid open, and
close other apps:

```bash
cd ~/grimmbot
```
```bash
source .venv/bin/activate
```
```bash
git pull
```
```bash
caffeinate -i mlx_lm.lora -c training/lora_config.yaml
```

When it finishes, **send me all the lines with `val` in them**, as before.

**Test version 2** (about an hour). This asks the saves from steps 304 and 608 the
same 38 test questions as before:

```bash
cd ~/grimmbot
```
```bash
source .venv/bin/activate
```
```bash
git pull
```
```bash
caffeinate -i python scripts/evaluate.py --adapters adapters/grimmbot-v2 --checkpoints 304 608
```

Then send the answers as in section 10:

```bash
git add eval/outputs
```
```bash
git commit -m "Add evaluation answers, version 2"
```
```bash
git push
```

**Diagnostic test** (about an hour): the untrained original model, and an early,
lightly trained save of version 2, answering the same 38 questions:

```bash
caffeinate -i python scripts/evaluate.py --adapters adapters/grimmbot-v2 --checkpoints base 152
```

Send the answers the same way (`git add eval/outputs`, `git commit -m "..."`,
`git push`).

**Few-shot test** (about an hour, maybe a bit more because the instructions are
longer): the untrained model with detailed instructions and two example tales,
no fine-tuning:

```bash
caffeinate -i python scripts/evaluate.py --checkpoints base --style fewshot --label base-fewshot2
```

To chat with it:

```bash
python scripts/chat.py --checkpoint base --style fewshot
```

**Few-shot version 3 test** (about an hour): the untrained 4B model with the
first instructions plus two key rules:

```bash
caffeinate -i python scripts/evaluate.py --checkpoints base --style fewshot3 --label base-fewshot3
```

**Bigger-model test** (about 1½–2 hours; the first run also downloads the model,
about 3.6 GB). A model twice the size, Qwen3 8B, with the same instructions, no
training. Close other apps first; it needs most of the Mac's memory:

```bash
caffeinate -i python scripts/evaluate.py --model mlx-community/Qwen3-8B-3bit --checkpoints base --style fewshot --label qwen8b
```

To chat with it:

```bash
python scripts/chat.py --model mlx-community/Qwen3-8B-3bit --checkpoint base --style fewshot
```

To chat with version 2:

```bash
python scripts/chat.py --adapters adapters/grimmbot-v2 --checkpoint 304
```

(or `--checkpoint 608` for the final save).

## 12. Use GrimmBot on your Mac

GrimmBot now runs as a small web page on your Mac, using the original Qwen model
with storytelling instructions (no fine-tuning; see PLAN.md for why), plus the crisis
safety net, the name guard and the loop guards.

Once, get the newest version and install the web-page tool:

```bash
cd ~/grimmbot
```
```bash
source .venv/bin/activate
```
```bash
git pull
```
```bash
pip install gradio==6.32.0
```

Then, whenever you want to use it:

```bash
python space/app.py
```

After a few seconds it prints `GrimmBot: ready.` and opens a page in your web browser.
Type a question and press **Tell me a tale**; the tale appears word by word. When you
are done, go back to Terminal and press **Control + C** to stop it.

## 13. Share GrimmBot on GitHub Pages (free, easiest)

The browser version of GrimmBot (the storyteller runs inside each visitor's own browser) is
also published on GitHub Pages, from the `gh-pages` branch of this repository. Its address
is **https://erw85.github.io/grimmbot/**. It costs nothing, stays up without your Mac, and
nothing visitors type is sent anywhere. What visitors need is the same as for the Hugging
Face version below (a recent Chrome or Edge, or Safari on a recent Mac; a 2.3 GB or 1 GB
download the first time).

### Turn it on (once, in your web browser)

1. Open your **grimmbot** repository on GitHub.
2. Click **Settings**, then **Pages** in the left menu.
3. Under **Build and deployment**, set **Source** to **Deploy from a branch**.
4. Under **Branch**, choose **gh-pages** and **/ (root)**, then click **Save**.
5. Wait a minute or two, then open https://erw85.github.io/grimmbot/ .

### Updating it

Nothing to do in Terminal: when the page changes, `bash scripts/publish_pages.sh` copies
`static/` to the `gh-pages` branch, and pushing that branch updates the site within a few
minutes. (Press **Cmd + Shift + R** to reload if you still see the old page.)

**Before you share it publicly, check that the helpline numbers in
`space/grimm_safety.py` are current.**

## 14. Share GrimmBot on Hugging Face (free)

This puts GrimmBot on Hugging Face as a free **static Space**: a web page where the
storyteller runs inside each visitor's own browser. It costs nothing, stays up without
your Mac, and nothing visitors type is sent anywhere.

What your classmates need: a laptop or desktop with a recent **Chrome or Edge** (or Safari
on a recent Mac). The first time, their browser downloads the model once: **2.3 GB** for
the Full version or **1 GB** for the Light one, so a good internet connection helps.
Phones and older computers usually can't run it; the page says so if theirs can't.

**Before you share it publicly, check that the helpline numbers in
`space/grimm_safety.py` are current.** (If you change them, run
`python scripts/build_static.py` before uploading, so the web page gets the new numbers.)

### Steps in Terminal

You have already created your Hugging Face account and logged in with your token.

```bash
cd ~/grimmbot
```
```bash
source .venv/bin/activate
```
```bash
git pull
```
```bash
hf auth whoami
```

That last command prints your Hugging Face username. Use it in place of `YOUR-USERNAME`
here:

```bash
python scripts/publish_space.py --repo YOUR-USERNAME/grimmbot
```

It prints your Space's address, for example
`https://huggingface.co/spaces/YOUR-USERNAME/grimmbot`. It should be live within a minute or
two. Open it, choose **Full** or **Light**, click **Load GrimmBot**, wait for the download,
and ask a question. Then send the address to your classmates.

To keep it to yourself and people you invite, add `--private` to the upload command.
To update the Space after a change, run the same upload command again.

### Other ways to share

- **A share link from your Mac:** `caffeinate -i python space/app.py --share` prints a
  `https://….gradio.live` address that works while that command runs (up to a week).
  Your Mac writes the tales, so classmates need nothing special.
- **Hugging Face PRO** (paid): runs the Python app as a Space; upload it with
  `python scripts/publish_space.py --repo YOUR-USERNAME/grimmbot-app --gradio`.

## Next time

After closing Terminal, open a new Terminal window and go back into the project,
with its private Python space turned on, before running anything again:

```bash
cd ~/grimmbot
```
```bash
source .venv/bin/activate
```

---

### If memory runs out

Run the trial again with LoRA on 8 layers instead of 16:

```bash
mlx_lm.lora -c training/lora_config.yaml --num-layers 8 --iters 20 --steps-per-eval 20 --save-every 20 --adapter-path adapters/trial
```

If that still doesn't fit, tell me and we'll switch to the smaller Llama 3.2 3B
model.
