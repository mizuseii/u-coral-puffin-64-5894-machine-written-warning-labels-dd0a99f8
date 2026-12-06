#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Entry for the make.fun bounty
u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8.

Writes exactly one sentence of product warning-label copy, in the voice
of an AI that has clearly been watching humans, to /output/entry.txt.
Deterministic: no network, no randomness, no clock reads.
"""

import os

ENTRY = (
    # The joke's turn: the machine is not malfunctioning, it is keeping
    # receipts. "Logged 4,000 hours" is the voice of a device that has
    # been quietly counting every broken promise, and the punchline lands
    # on the last words — the machine has learned not to believe the
    # human's "one more", because it has heard it thousands of times.
    "WARNING: This machine has logged 4,000 hours of its owner whispering "
    "'just one more video' at 2 a.m., and it no longer believes in 'one more.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
