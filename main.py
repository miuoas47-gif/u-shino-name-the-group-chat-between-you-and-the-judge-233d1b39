#!/usr/bin/env python3
"""Write one funny group chat name for the chat between the author and
the make.fun judge AI to entry.txt.

Deterministic, stdlib only, no network, no arguments.
"""

import os

ENTRY = "Me and the Robot Who Decides If I'm Funny"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
