"""Shared Claude API helper for the data-preparation scripts.

Needs ANTHROPIC_API_KEY in the environment (or an `ant auth login` profile).
"""
import json

MODEL = "claude-opus-5-5"

_client = None


def client():
    global _client
    if _client is None:
        import anthropic
        _client = anthropic.Anthropic()
    return _client


def structured_call(system, user, schema, effort="low", max_tokens=16000):
    """One request whose reply is JSON matching `schema`. Returns (data, usage).

    Refusals fall back to another model server-side (`fallbacks="default"`);
    if the whole chain refuses, or the reply is cut off, this raises.
    """
    response = client().beta.messages.create(
        model=MODEL,
        max_tokens=max_tokens,
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
        output_config={
            "effort": effort,
            "format": {"type": "json_schema", "schema": schema},
        },
        system=system,
        messages=[{"role": "user", "content": user}],
    )
    if response.stop_reason == "refusal":
        raise RuntimeError(f"refused: {getattr(response.stop_details, 'category', None)}")
    if response.stop_reason == "max_tokens":
        raise RuntimeError("reply cut off at max_tokens")
    text = next(b.text for b in response.content if b.type == "text")
    return json.loads(text), response.usage


def load_store(path):
    """A results file: {"tales": {id: {"sha": ..., ...result}}}."""
    from pathlib import Path
    path = Path(path)
    return json.loads(path.read_text()) if path.exists() else {"tales": {}}


def save_store(path, data):
    from pathlib import Path
    data["tales"] = dict(sorted(data["tales"].items(),
                                key=lambda kv: (kv[0].startswith("L"), kv[0].zfill(6))))
    Path(path).write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")


def run_per_tale(tales, ask, store_path, sha_of, describe, workers=4):
    """Run `ask(tale) -> (result_dict, usage)` for each tale not yet done.

    Results are saved after every tale under store_path, keyed by tale id with
    the text hash `sha_of(tale)`, so an interrupted run resumes where it stopped
    and a tale whose text changed is redone. `describe(tale, result)` gives a
    progress line. Exits non-zero if any tale failed.
    """
    import sys
    import threading
    from concurrent.futures import ThreadPoolExecutor, as_completed

    data = load_store(store_path)
    todo = [t for t in tales if data["tales"].get(t["id"], {}).get("sha") != sha_of(t)]
    print(f"{len(todo)} of {len(tales)} tales to do", file=sys.stderr)
    lock = threading.Lock()
    tokens = {"in": 0, "out": 0}
    failures = []
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = {pool.submit(ask, t): t for t in todo}
        for fut in as_completed(futures):
            t = futures[fut]
            try:
                result, usage = fut.result()
            except Exception as e:  # keep going; report at the end
                failures.append(t["id"])
                print(f"  {t['id']:>5} FAILED: {e!r}", file=sys.stderr)
                continue
            with lock:
                data["tales"][t["id"]] = {"sha": sha_of(t), **result}
                save_store(store_path, data)
                tokens["in"] += usage.input_tokens
                tokens["out"] += usage.output_tokens
            print(f"  {t['id']:>5} {t['title'][:40]:40} {describe(t, result)}", file=sys.stderr)
    print(f"done; tokens in {tokens['in']:,}, out {tokens['out']:,}; "
          f"failed: {', '.join(failures) or 'none'}", file=sys.stderr)
    if failures:
        sys.exit(1)
