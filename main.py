#!/usr/bin/env python3
"""One Sentence: The Lie You Tell Yourself Every Morning.

Writes a single sentence (at most 240 characters) to entry.txt inside
MAKEFUN_OUTPUT_DIR (default /output) and prints it.

Finisher note: the second alarm is the negotiation, the made bed and
the stretching are the campaign promises, and the thumb checking the
weather for the third time is the actual government. Stdlib only,
deterministic.
"""

import os

ENTRY = (
    "I tell myself I'll get up on the second alarm, make the bed, and "
    "be a person who stretches, while my thumb is already opening the "
    "weather app for the third time."
)


def main() -> None:
    # Exactly one sentence: a single terminal period, no abbreviations.
    assert len(ENTRY) <= 240, len(ENTRY)
    assert ENTRY.count(".") == 1 and ENTRY.endswith(".")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
