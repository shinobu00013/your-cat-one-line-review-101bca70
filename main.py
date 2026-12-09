#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes exactly one sentence — the cat's verdict on your life choices —
to /output/entry.txt. Deterministic, stdlib-only.
"""

import os

LINE = "Reviewed your life choices: the box was free, the bed was warm, and you still chose the 3 AM zoomies."
# The verdict is final: the cat has spoken, and the box was the right call.


def main():
    assert 1 <= len(LINE) <= 180, "line out of gate"
    assert LINE.count("\n") == 0, "must be a single line"
    assert LINE.count(".") == 1 and LINE.endswith("."), "must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
