"""GrimmBot: ask anything, and hear a tale in the manner of the Brothers Grimm.

Runs in two places with the same behaviour (grimm_core.py):
- on an Apple Silicon Mac, with Apple's MLX:   python space/app.py
  (add --share for a temporary public link others can use while it runs)
- on Hugging Face Spaces (or any other computer), with llama.cpp.
The engine is chosen automatically; set GRIMMBOT_ENGINE=mlx or llama to force one.

Model: Qwen3-4B-Instruct-2507 (Apache-2.0), used as is, with no fine-tuning
(PLAN.md explains why: fine-tuning broke its storytelling).
"""
import os
import platform
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gradio as gr  # noqa: E402

from grimm_core import tell  # noqa: E402

MLX_MODEL = "mlx-community/Qwen3-4B-Instruct-2507-4bit"
GGUF_REPO = "unsloth/Qwen3-4B-Instruct-2507-GGUF"
GGUF_FILE = "Qwen3-4B-Instruct-2507-Q4_K_M.gguf"


def choose_engine():
    forced = os.environ.get("GRIMMBOT_ENGINE")
    if forced:
        return forced
    if sys.platform == "darwin" and platform.machine() == "arm64":
        try:
            import mlx_lm  # noqa: F401
            return "mlx"
        except ImportError:
            pass
    return "llama"


def mlx_engine():
    """Apple's MLX: fast on an M1/M2/M3 Mac."""
    from mlx_lm import load, stream_generate
    from mlx_lm.sample_utils import make_logits_processors, make_sampler
    model, tokenizer = load(MLX_MODEL)

    def stream(messages, s):
        prompt = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True,
                                               enable_thinking=False)
        for chunk in stream_generate(
                model, tokenizer, prompt, max_tokens=s["max_tokens"],
                sampler=make_sampler(temp=s["temp"], top_p=s["top_p"]),
                logits_processors=make_logits_processors(
                    repetition_penalty=s["repetition_penalty"],
                    repetition_context_size=s["repetition_context"])):
            yield chunk.text
    return stream


def llama_engine():
    """llama.cpp: runs on ordinary processors (Hugging Face's free CPU Spaces)."""
    from llama_cpp import Llama
    llm = Llama.from_pretrained(
        repo_id=GGUF_REPO, filename=GGUF_FILE,
        n_ctx=4096,                      # instructions + examples (~1,500 tokens) + a tale
        n_threads=os.cpu_count(),
        last_n_tokens_size=256,          # the repetition penalty looks back this far
        verbose=False)

    def stream(messages, s):
        for part in llm.create_chat_completion(
                messages=messages, stream=True, max_tokens=s["max_tokens"],
                temperature=s["temp"], top_p=s["top_p"], repeat_penalty=s["repetition_penalty"]):
            piece = part["choices"][0]["delta"].get("content")
            if piece:
                yield piece
    return stream


ENGINE = choose_engine()
print(f"GrimmBot: loading the model with {ENGINE}...", flush=True)
STREAM = mlx_engine() if ENGINE == "mlx" else llama_engine()
print("GrimmBot: ready.", flush=True)


def answer(message):
    message = (message or "").strip()
    if not message:
        yield "Ask me something, or ask for a tale."
        return
    import threading
    pieces = []
    done = {}

    # tell() calls on_text as the tale is written; run it in a thread so the page can
    # show the tale as it grows. (When the message names a real person, the tale is
    # checked first and arrives all at once.)
    worker = threading.Thread(target=lambda: done.update(tell(message, STREAM, on_text=pieces.append)))
    worker.start()
    yield "…the tale is being written…"
    shown = 0
    while True:
        worker.join(timeout=0.2)
        if len(pieces) > shown:
            shown = len(pieces)
            yield "".join(pieces)
        if not worker.is_alive():
            break
    text = "".join(pieces)
    if done.get("looped"):
        text += "\n\n[The tale began repeating itself and was stopped. Try asking again.]"
    yield text


ABOUT = """**GrimmBot** answers whatever you ask with a tale in the manner of the Brothers Grimm,
where cruelty, greed and broken promises are repaid, often harshly. Built as a class project
from Margaret Hunt's 1884 translation of the *Household Tales*.

*These are dark fairy tales, not advice. If you are in danger or thinking of harming yourself,
GrimmBot will set the stories aside and point you to real help; please contact your local
emergency number or a helpline.*"""

EXAMPLES = [
    "Is it ever right to break a promise?",
    "My neighbour gets jealous of everything I have. How does that end?",
    "Tell me a tale about a greedy miller.",
    "Tell me a gentle bedtime tale for a five-year-old.",
    "Why shouldn't you make fun of people who are poor?",
]

with gr.Blocks(title="GrimmBot") as demo:
    gr.Markdown("# GrimmBot")
    gr.Markdown(ABOUT)
    question = gr.Textbox(label="Your question", placeholder="Ask anything, or ask for a tale…", lines=2)
    ask = gr.Button("Tell me a tale", variant="primary")
    tale = gr.Textbox(label="GrimmBot", lines=18, interactive=False)
    gr.Examples(EXAMPLES, inputs=question)
    if ENGINE == "llama":
        gr.Markdown("*On the free Hugging Face hardware a tale takes a few minutes to write. "
                    "It appears word by word as it is written.*")
    ask.click(answer, inputs=question, outputs=tale)
    question.submit(answer, inputs=question, outputs=tale)

if __name__ == "__main__":
    # --share: also give the page a temporary public address (*.gradio.live), so
    # others can use GrimmBot running on this computer. It lasts up to a week, as
    # long as this program keeps running.
    on_space = bool(os.environ.get("SPACE_ID"))
    share = "--share" in sys.argv[1:]
    demo.queue(default_concurrency_limit=1).launch(inbrowser=not on_space, share=share)
