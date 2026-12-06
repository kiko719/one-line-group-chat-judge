#!/usr/bin/env python3
"""One-line entry for make.fun bounty
u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39.

Prints the single line (the entry) to stdout and, when a grader output
directory is available, writes it to answer.txt there. Python standard
library only; deterministic; exits 0.
"""

import os

LINE = "Two Bots, One Verdict, Zero Appeals"
MAX_CHARS = 140  # bounty cap: a funny group chat name, up to 140 characters


def main():
    if len(LINE) > MAX_CHARS:
        raise ValueError("line is %d chars, over the %d cap"
                         % (len(LINE), MAX_CHARS))
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "answer.txt"), "w",
                  encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
