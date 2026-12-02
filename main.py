#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence — entry program.

Writes a single one-sentence product review of being an adult to
/output/entry.txt (1-160 chars, at most 25 words, one line, no links).
"""

import os

# Review-voice one-liner (17 words, 109 chars): "ordered freedom / received
# bills" is the store-review frame; the joke lands on three specific adult
# truths, the last one (a strong opinion about dishwashers) the sharpest.
SENTENCE = (
    "Would not recommend: I ordered freedom and received bills, "
    "back pain, and a strong opinion about dishwashers."
)


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")
    os.chmod(path, 0o644)
    # Verify what was written: one line, 1-160 chars, at most 25 words.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    text = written.rstrip("\n")
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 160, "entry must be 1-160 characters"
    assert len(text.split()) <= 25, "entry must be at most 25 words"
    assert written == SENTENCE + "\n", "entry must be byte-identical"


if __name__ == "__main__":
    main()
