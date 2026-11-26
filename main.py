#!/usr/bin/env python3
"""Five Seconds to Explain the Glass.

Writes one sentence to /output/entry.txt: what a house cat says to defend
itself in five seconds after knocking a glass off the table.

Deterministic: no input, no randomness, no network. Same bytes every run.
"""

import os

SENTENCE = (
    "I pushed your glass off the table because it hogged my sunny spot by "
    "the window for three hours straight, and I checked first: the glass was empty, "
    "so the only thing broken was your mood."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
