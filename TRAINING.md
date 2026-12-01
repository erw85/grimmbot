# Training GrimmBot on your Mac

This guide trains GrimmBot on a MacBook with an M1 chip and 8 GB of memory. It
uses Apple's free MLX tools; nothing here costs money. Do the steps in order and
copy each command exactly. Each grey box is one command: paste it into Terminal and
press Return, then wait for it to finish before the next one.

**What you need:** an Apple Silicon Mac (M1 or later), about 8 GB of free disk
space, and a few hours when the Mac can stay plugged in and awake. Close other
apps, especially web browsers, while training runs; training needs most of
the memory.

---

## 1. Open Terminal

Press **Command + Space**, type **Terminal**, and press Return.

## 2. Install the tools (once)

If you have never installed Homebrew, install it first. It will ask for your Mac
password (nothing appears as you type; that's normal):

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

When it finishes, it may print two or three lines under **Next steps** to add
Homebrew to your path. Copy and run those lines, then continue.

Install Python and Git:

```bash
brew install python@3.12 git
```

## 3. Get the project (once)

```bash
git clone https://github.com/erw85/grimmbot.git
```
```bash
cd grimmbot
```
```bash
git checkout claude/modest-albattani-lybf9d
```

Create a private Python space for the project and install MLX:

```bash
python3.12 -m venv .venv
```
```bash
source .venv/bin/activate
```
```bash
pip install mlx-lm==0.32.2
```

## 4. Trial run (about 10–20 minutes)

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

## 5. Full training run (a few hours)

Plug in the charger. This command keeps the Mac awake while it trains
(`caffeinate`) and runs the full training:

```bash
caffeinate -i mlx_lm.lora -c training/lora_config.yaml
```

Every 112 steps it prints a **Val loss** line and saves progress in
`adapters/grimmbot`. If it gets interrupted, tell me; it can be resumed from the
last save.

## 6. Talk to GrimmBot

When training finishes, start a chat with it:

```bash
mlx_lm.chat --model mlx-community/Qwen3-4B-Instruct-2507-4bit --adapter-path adapters/grimmbot --system-prompt "$(cat training/system_prompt.txt)" --max-tokens 2000
```

Type a question, such as *Is it ever right to break a promise?*, and press Return.
Type `q` and press Return to quit.

## Next time

After closing Terminal, you need to go back into the project before running
anything again:

```bash
cd grimmbot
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
