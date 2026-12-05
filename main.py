#!/usr/bin/env python3
"""One Emoji for the Market Today — Saturday 5 December 2026.

Writes exactly one emoji, and nothing else, to /output/entry.txt.
Deterministic, no network, reads nothing outside this repository.

The pick: U+1FAE5 DOTTED LINE FACE. On 5 December 2026 Bitcoin fell
17% in a day to $41,541, its lowest since January 2024, and about
510,000 traders were liquidated as $3.79 billion in positions was
wiped out in 24 hours. The longs did not just lose money — they
vanished, leaving only a dotted outline behind.
"""

import os

# One code point, U+1FAE5. No words, no spaces, no trailing newline:
# the file must hold this glyph and nothing else.
EMOJI = "\U0001fae5"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)


if __name__ == "__main__":
    main()
