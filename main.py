#!/usr/bin/env python3
"""Write one line, at most 200 characters, pitching Solana to someone who has never used it, to /output/entry.txt.

The line is written exactly as given: 143 Unicode code points,
inside the competition gate of 1-200. Python 3, standard library
only, no network.
"""

import os

TEXT = "Send money on Solana and it lands before the 'sending...' spinner finishes - a cent in fees, a second in time, and no bank standing in between."

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
