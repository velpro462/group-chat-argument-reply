#!/usr/bin/env python3
"""Write the one reply that ends any group-chat argument.

The line is a trap with a price tag: replying to dispute it means
admitting you are wrong *and* paying for dinner, so the only winning
move is silence. The mock-official "Court adjourned" closes the thread
like a gavel.
"""

import os

MAX_CHARS = 280
MAX_WORDS = 25

ENTRY = (
    "Ruling: whoever types next admits they're wrong "
    "and pays for dinner. Court adjourned."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 280 characters, not only white space;
    # the brief also caps the message at 25 words.
    assert ENTRY.strip(), "entry must not be only white space"
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} characters"
    assert len(ENTRY.split()) <= MAX_WORDS, f"entry is {len(ENTRY.split())} words"
    ENTRY.encode("utf-8")  # must be encodable as UTF-8

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
