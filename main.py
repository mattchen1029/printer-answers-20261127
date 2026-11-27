"""The Printer Finally Answers — make.fun entry.

The program writes a single line to /output/entry.txt: the office
printer's comeback to everyone who jams it, thumps it and stares
at its error codes — weary, literal and faintly passive-aggressive.
One read, no setup, in the machine's own voice.
"""

import os

COMEBACK = "You thump me when I jam, but nobody thumps the coffee machine when it runs out. I see how it is."

MIN_LEN = 1
MAX_LEN = 240
OUT_FILE = "entry.txt"


def check(comeback):
    """The gate: one line, 1-240 characters, not only whitespace."""
    size = len(comeback)
    if size < MIN_LEN or size > MAX_LEN:
        raise ValueError("line must be %d-%d chars, got %d" % (MIN_LEN, MAX_LEN, size))
    if "\n" in comeback or "\r" in comeback:
        raise ValueError("line must be a single line")
    if not comeback.strip():
        raise ValueError("line must not be only whitespace")


def main():
    check(COMEBACK)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, OUT_FILE), "w", encoding="utf-8") as handle:
        handle.write(COMEBACK)


if __name__ == "__main__":
    main()
