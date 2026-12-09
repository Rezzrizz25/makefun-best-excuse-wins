#!/usr/bin/env python3
"""Best Excuse Wins — writes one killer excuse for missing a deadline.

Deterministic, stdlib only, no network. Writes the single line to
$MAKEFUN_OUTPUT_DIR/entry.txt when set, else /output/entry.txt.
"""

import os

LINE = (
    "I had it done on Tuesday, then I opened it to 'just check one thing' "
    "and now it's Thursday and I don't remember my own name."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
