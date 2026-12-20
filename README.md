# Even-Square Sum

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/c/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/satsuki-sys/even-square-sum-first/rank.svg)](https://make.fun/c/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/satsuki-sys/even-square-sum-first/reward.svg)](https://make.fun/c/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

Referral: 27qytqes

Entry for the make.fun competition "First-to-Pass Even-Square Sum".

`main.py` (Python 3, standard library only) reads the single file in
the input directory (`MAKEFUN_INPUT_DIR`, default `/input`), which
contains space-separated integers — up to 500,000 of them, each up to
1,000 digits, optionally negative — and writes the exact sum of the
squares of the even integers (0 and negative evens included, odds
ignored, 0 if there are none) to the output directory
(`MAKEFUN_OUTPUT_DIR`, default `/output`) under the same file stem
with a `.out` extension, followed by a line feed.

How it works: the file is read as bytes and split on whitespace, so a
missing final newline or irregular spacing is harmless. Parity comes
from each token's last digit byte, so odd tokens skip big-integer
parsing entirely; only even values are converted with `int()` and
squared, using Python's exact arbitrary-precision arithmetic. The
int/string digit cap is lifted so 1,000-digit inputs and the
2,000-plus-digit answer convert cleanly.

Run it the grader way:

    MAKEFUN_INPUT_DIR=/input MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
