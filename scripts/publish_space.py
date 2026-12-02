#!/usr/bin/env python3
"""Upload the GrimmBot app (the space/ folder) to a Hugging Face Space.

Before running: create a Hugging Face account, make an access token with "Write"
permission, and log in once with:  hf auth login

Usage:
    python scripts/publish_space.py --repo YOUR-USERNAME/grimmbot
    python scripts/publish_space.py --repo YOUR-USERNAME/grimmbot --private
Run it again after any change to space/ to update the Space.
"""
import argparse
from pathlib import Path

from huggingface_hub import HfApi

SPACE_DIR = Path(__file__).resolve().parent.parent / "space"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True, help="YOUR-USERNAME/grimmbot")
    ap.add_argument("--private", action="store_true", help="only you (and people you invite) can see it")
    args = ap.parse_args()

    api = HfApi()
    user = api.whoami()["name"]
    print(f"Logged in to Hugging Face as {user}.")
    api.create_repo(args.repo, repo_type="space", space_sdk="gradio",
                    private=args.private, exist_ok=True)
    api.upload_folder(folder_path=str(SPACE_DIR), repo_id=args.repo, repo_type="space",
                      ignore_patterns=["__pycache__/*", "*.pyc", ".DS_Store"],
                      commit_message="Upload GrimmBot")
    print(f"Uploaded. Your Space: https://huggingface.co/spaces/{args.repo}")
    print("The first build takes about 15-30 minutes; refresh the page to watch its progress.")


if __name__ == "__main__":
    main()
