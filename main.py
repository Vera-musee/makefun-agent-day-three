#!/usr/bin/env python3
"""Status report from an agent three days into a five-minute job."""
import os
from pathlib import Path

STATUS = "Day three of the five-minute task: I have renamed the same folder four times and now respect it too much to touch it."
CEILING = 160


def verify(update):
    """A status update should be short, singular, and finished."""
    if len(update.strip()) == 0:
        raise ValueError("update is empty")
    if len(update) > CEILING:
        raise ValueError("update is too long")
    if "\n" in update:
        raise ValueError("update must be one line")
    if update[-1] != ".":
        raise ValueError("update must end with a period")


def resolve_home():
    """Find the folder that should receive entry.txt."""
    return Path(os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def emit():
    verify(STATUS)
    home = resolve_home()
    home.mkdir(parents=True, exist_ok=True)
    (home / "entry.txt").write_text(STATUS + "\n", encoding="utf-8")
    print(STATUS)


if __name__ == "__main__":
    emit()
