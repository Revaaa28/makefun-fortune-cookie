#!/usr/bin/env python3
"""make.fun bounty u-eager-stork-81-9647-fortune-cookie-funnies-for-866bde2a entry.

Writes one fortune cookie message for a software engineer to
/output/entry.txt. Deterministic: stdlib only, no network, no
randomness, no clock — two runs produce byte-identical output.
The line itself is a fixed string: the on-call phone rings at
3:12 AM, and the caller is the engineer's own code, asking for help.
"""

import os

LINE = (
    "The on-call phone will ring at 3:12 AM. "
    "It will be your own code, asking for help."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Local gate, mirroring the sealed scorer: 1 to 120 characters, one line.
    # The line is 82 characters; the assert guards the gate if it is ever edited.
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE
    assert LINE.strip() == LINE
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Exactly the line, UTF-8, no trailing newline.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
