#!/usr/bin/env python3
"""Upload GrimmBot to a Hugging Face Space.

By default it uploads the free browser version (the static/ folder): the model runs in
each visitor's browser. --gradio uploads the Python app (space/) instead, which needs a
Hugging Face PRO subscription.

Before running: create a Hugging Face account, make an access token with "Write"
permission, and log in once with:  hf auth login

Usage:
    python scripts/publish_space.py --repo YOUR-USERNAME/grimmbot
    python scripts/publish_space.py --repo YOUR-USERNAME/grimmbot --private
    python scripts/publish_space.py --repo YOUR-USERNAME/grimmbot --gradio   # needs PRO
Run it again after any change to space/ to update the Space.
"""
import argparse
from pathlib import Path

from huggingface_hub import HfApi

ROOT = Path(__file__).resolve().parent.parent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True, help="YOUR-USERNAME/grimmbot")
    ap.add_argument("--private", action="store_true", help="only you (and people you invite) can see it")
    ap.add_argument("--gradio", action="store_true", help="upload the Python app instead (needs PRO)")
    args = ap.parse_args()
    folder, sdk = (ROOT / "space", "gradio") if args.gradio else (ROOT / "static", "static")

    api = HfApi()
    user = api.whoami()["name"]
    print(f"Logged in to Hugging Face as {user}.")
    api.create_repo(args.repo, repo_type="space", space_sdk=sdk,
                    private=args.private, exist_ok=True)
    api.upload_folder(folder_path=str(folder), repo_id=args.repo, repo_type="space",
                      ignore_patterns=["__pycache__/*", "*.pyc", ".DS_Store"],
                      commit_message="Upload GrimmBot")
    print(f"Uploaded. Your Space: https://huggingface.co/spaces/{args.repo}")
    if args.gradio:
        print("The first build takes about 15-30 minutes; refresh the page to watch its progress.")
    else:
        print("It should be live within a minute or two.")


if __name__ == "__main__":
    main()
