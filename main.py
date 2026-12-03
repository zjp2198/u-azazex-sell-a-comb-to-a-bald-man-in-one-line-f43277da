#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line.

Writes one sales line - a dead-straight pitch for a comb, priced and
aimed at the buyer who needs it least - to /output/entry.txt.
"""

import os
import sys

LINE = 'Our finest comb, $6 \u2014 engineered for the hair you have, perfected for the hair you\u2019ll grow back, and guaranteed to outlast both.'


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1-199 characters,
    # a single line, not only white space. Fail loudly instead of
    # shipping a bad entry.
    text = LINE.strip()
    if not text:
        print("entry line is empty", file=sys.stderr)
        sys.exit(1)
    if len(text) > 199:
        print(f"entry line fails the gate: {len(text)} chars > 199", file=sys.stderr)
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("entry line must be a single line", file=sys.stderr)
        sys.exit(1)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read back and verify: the grader reads these exact bytes.
    with open(path, "rb") as f:
        written = f.read().decode("utf-8")
    if written != text:
        print("entry.txt round-trip mismatch", file=sys.stderr)
        sys.exit(1)
    print(text)


if __name__ == "__main__":
    main()
