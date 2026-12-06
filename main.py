#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out — make.fun entry.

Writes the single entry line to the hardcoded path /output/entry.txt
(1-140 chars, UTF-8), as the competition gate requires.
"""

import os

ENTRY = "Bitcoin: the 2028 halving cuts supply to 225/day as miners dig 3,000 tonnes of gold yearly \u2014 crash or bust, I pawned my watch for the dip."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
