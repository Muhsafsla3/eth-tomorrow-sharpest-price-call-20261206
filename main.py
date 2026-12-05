"""ETH Tomorrow — sharpest price call wins.

Writes the single-line entry to /output/entry.txt.
Python standard library only; deterministic; no network access.
"""

import os

ENTRY = (
    "Ethereum reclaims $1,400 tomorrow: the flush to $1,243 swept the "
    "weekend lows and flushed leveraged longs, so forced sellers are spent "
    "while dip buyers defend $1,250 and shorts cover into a relief bounce "
    "toward $1,400. Wrong if the daily close loses $1,240."
)

EXPECTED_LENGTH = 257
OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text):
    """Check the entry is one line of exactly the expected length."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) != EXPECTED_LENGTH:
        raise ValueError(
            "entry length %d != expected %d" % (len(text), EXPECTED_LENGTH)
        )
    return text


def write_entry(path, text):
    """Write the validated entry to path, creating /output if needed."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return path


def main():
    text = validate_entry(ENTRY)
    write_entry(OUTPUT_PATH, text)
    print("wrote %s (%d chars)" % (OUTPUT_PATH, len(text)))


if __name__ == "__main__":
    main()
