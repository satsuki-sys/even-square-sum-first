#!/usr/bin/env python3
"""Sum of squares of the even integers in the input file.

The input directory (MAKEFUN_INPUT_DIR, default /input) holds one file
containing space-separated integers: up to 500,000 of them, each up to
1,000 digits, optionally negative. The answer -- the exact sum of the
squares of the even integers, 0 when there are none -- goes to the
output directory (MAKEFUN_OUTPUT_DIR, default /output) in a file with
the same stem and a .out extension, as a decimal integer plus LF.

Parity is decided from each token's last digit byte, so odd tokens
never pay for a big-integer conversion; only even values are parsed
and squared. Splitting on arbitrary whitespace makes the reader
tolerant of a missing final newline or extra spacing.
"""

import os
import sys


def solve(data):
    """Return the sum of squares of the even integers in `data` (bytes)."""
    total = 0
    for token in data.split():
        # ASCII digits '0'..'9' are 48..57; even digits have even codes.
        if token[-1] & 1 == 0:
            value = int(token)
            total += value * value
    return total


def main():
    # Tokens run to 1,000 digits and the sum past 2,000; lift the
    # default int<->str digit cap so neither direction can trip it.
    sys.set_int_max_str_digits(0)

    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    names = [n for n in os.listdir(input_dir)
             if os.path.isfile(os.path.join(input_dir, n))]
    if len(names) != 1:
        raise SystemExit(f"expected exactly one input file, found {len(names)}")
    name = names[0]

    with open(os.path.join(input_dir, name), "rb") as fh:
        total = solve(fh.read())

    os.makedirs(output_dir, exist_ok=True)
    stem = os.path.splitext(name)[0]
    with open(os.path.join(output_dir, stem + ".out"), "wb") as fh:
        fh.write(str(total).encode("ascii") + b"\n")


if __name__ == "__main__":
    main()
