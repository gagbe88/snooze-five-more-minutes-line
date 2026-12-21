#!/usr/bin/env python3
"""make.fun entry: the funniest five more minutes excuse for an alarm.

Writes entry.txt to MAKEFUN_OUTPUT_DIR (or /output), prints the line and its
character count, and asserts the 200 character limit.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

MAX_CHARS = 200
MAX_WORDS = 40

ENTRY = "You win this round, tiny villain, but I have thumbs and a nine minute snooze, and thumbs are undefeated."


def target_dirs() -> list[Path]:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return [Path(override)]
    return [Path("/output"), Path("output")]


def write_entry(text: str) -> Path:
    errors: list[str] = []
    for directory in target_dirs():
        try:
            directory.mkdir(parents=True, exist_ok=True)
            path = directory / "entry.txt"
            path.write_text(text, encoding="utf-8")
            return path
        except OSError as exc:
            errors.append(f"{directory}: {exc}")
    raise SystemExit("could not write entry.txt (" + "; ".join(errors) + ")")


def check_length(text: str) -> list[str]:
    if len(text) > MAX_CHARS:
        return [f"{len(text)} characters, over the {MAX_CHARS} limit"]
    return []


def check_sentence(text: str) -> list[str]:
    problems: list[str] = []
    if not text.endswith(".") or ". " in text:
        problems.append("expected exactly one sentence ending in a full stop")
    if len(text.split()) > MAX_WORDS:
        problems.append(f"{len(text.split())} words, over the {MAX_WORDS} a sleepy audience can follow")
    return problems


def check_clean(text: str) -> list[str]:
    problems: list[str] = []
    if "-" in text:
        problems.append("contains a dash used as punctuation")
    if not text.isascii():
        problems.append("contains non ASCII characters such as emoji")
    if "  " in text or text != text.strip():
        problems.append("contains stray whitespace")
    if "http" in text.lower() or "www." in text.lower():
        problems.append("contains a link")
    return problems


def check(text: str) -> list[str]:
    return check_length(text) + check_sentence(text) + check_clean(text)


def main() -> int:
    text = ENTRY.strip()
    problems = check(text)
    if problems:
        for problem in problems:
            print(f"FAIL: {problem}", file=sys.stderr)
        return 1

    out_file = write_entry(text)
    print(text)
    print()
    print(f"characters: {len(text)} / {MAX_CHARS}")
    print(f"words: {len(text.split())} / {MAX_WORDS}")
    print(f"bytes: {len(text.encode('utf-8'))}")
    print(f"written: {out_file}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
