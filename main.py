#!/usr/bin/env python3
"""The Easiest Bounty in the World — one-word entry.

The whole bounty is choosing one word well. The word chosen here is
"petrichor": the scent of rain on dry earth. It is beautiful, strange,
and fresh — a word most people have felt but few can name — and it
stands alone with no explanation or context needed.

This program writes exactly that one word, and nothing else, to
entry.txt in the output directory.
"""

import os
import sys

WORD = "petrichor"

OUTPUT_NAME = "entry.txt"


def validate_word(word):
    """Check the entry is exactly one word: non-empty, no spaces,
    no newlines, no surrounding whitespace. The judge's first
    criterion is that the entry is exactly one word, so anything
    else loses to any real single word."""
    if not word or not word.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if word != word.strip():
        raise ValueError("entry must have no surrounding whitespace")
    if any(ch.isspace() for ch in word):
        raise ValueError("entry must be a single word with no spaces or newlines")
    return word


def main():
    print("[easiest-bounty] starting: writing the one-word entry", flush=True)
    word = validate_word(WORD)
    print("[easiest-bounty] validated entry: exactly one word", flush=True)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD)
    print("[easiest-bounty] wrote %r to %s (%d bytes)" % (WORD, path, len(WORD.encode("utf-8"))), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
