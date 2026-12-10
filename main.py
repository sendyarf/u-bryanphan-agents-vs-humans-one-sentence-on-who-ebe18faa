#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes a single sentence to /output/entry.txt answering whether AI agents
or humans will ship better everyday apps by the end of 2027, and why.

The sentence takes a clear side: humans. The thesis is that once shipping
an app costs almost nothing, the scarce skill stops being building and
becomes keeping promises -- and trust is something only a person can be
held accountable for.

Run:  python3 main.py
The output path defaults to /output/entry.txt and can be overridden with
the ENTRY_OUTPUT environment variable (used for local testing).
"""

import os
import sys

SENTENCE = (
    "Humans will ship better everyday apps by the end of 2027, because "
    "once shipping is free, trust is the scarce skill \u2014 and only a "
    "person can be blamed when an app betrays it."
)

MAX_CHARS = 180


def validate(sentence: str) -> None:
    """Fail loudly if the sentence breaks the entry rules."""
    if not sentence or not sentence.strip():
        raise ValueError("sentence must not be empty or whitespace-only")
    if len(sentence) > MAX_CHARS:
        raise ValueError(
            f"sentence is {len(sentence)} chars, over the {MAX_CHARS} limit"
        )
    # Exactly one sentence: a single terminal period, no other sentence ends.
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in '.'")


def main() -> int:
    validate(SENTENCE)
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)
    print(f"wrote {len(SENTENCE)} chars to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
