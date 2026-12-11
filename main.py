#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Writes a single one-line excuse to /output/entry.txt: the excuse that
comes right after "it works on my machine" when it very clearly does not
work anywhere else.
"""

import os
import sys

LINE = (
    "because at 3 a.m. it ran on my laptop's warm cache and an env var "
    "I set in 2019 and never wrote down \u2014 while the CEO watched the demo."
)


def main() -> int:
    # This competition ships no input data (input_data: null), but the
    # harness hands runs an input directory all the same: accept it so
    # the program runs unchanged wherever the grader mounts it.
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    _ = input_dir  # No input files are read; the line below is the entry.
    if not 1 <= len(LINE) <= 200:
        print(f"entry line is {len(LINE)} characters, must be 1-200",
              file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
