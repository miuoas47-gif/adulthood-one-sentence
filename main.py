#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence.

Writes a single-sentence product-style review of adulthood to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Spec (from the competition rules): one sentence, at most 25 words,
1 to 160 characters of UTF-8 text, a single line, no links, images
or line breaks, in the voice of an online store review: witty,
painfully honest, and true for almost everyone.

Stdlib only, no arguments, no network, deterministic, exit 0.
"""

import os
import stat
import sys

# 21 words, 122 characters: review voice ("Two stars"), the broken
# promise of freedom, and three specific adult truths (rent, sleeping
# wrong, laundry) landing on the punchline.
SENTENCE = (
    "Two stars: adulthood promised freedom, but it's paying rent to "
    "sleep wrong, wake up broken, and fold laundry you wore once."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
