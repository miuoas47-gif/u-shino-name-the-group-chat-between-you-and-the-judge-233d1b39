#!/usr/bin/env python3
"""Entry generator for the make.fun bounty
"Name the Group Chat Between You and the Judge AI".

Writes one funny group chat name for the chat between a person and the
AI that scores these contests, as plain text to entry.txt.

Deterministic, stdlib only, no network, no arguments.
"""

import os

ENTRY = "Don't Judge Me (It's Literally Your Job)"

MAX_CHARS = 140


def self_check(text: str) -> None:
    """Enforce the bounty gate before writing: one non-blank line,
    1-140 characters, no embedded newline."""
    if not text or not text.strip():
        raise SystemExit("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "out"
    )
    os.makedirs(output_dir, exist_ok=True)
    text = ENTRY.strip()
    self_check(text)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
