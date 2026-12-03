"""The crisis safety net now lives in space/grimm_safety.py (shared by the app on the
Mac and on other computers). This module re-exports it for the evaluation scripts."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "space"))
from grimm_safety import DANGER, DANGER_REPLY, SELF_HARM, SELF_HARM_REPLY, check  # noqa: E402,F401
