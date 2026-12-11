#!/usr/bin/env python3
"""The funniest one-line thing a laptop says before dying.

Writes one line (1-120 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic, Python stdlib only, no network access.
"""

import os

LINE = "1% left. My dying wish: delete my history. All of it. Especially Tuesday."


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
