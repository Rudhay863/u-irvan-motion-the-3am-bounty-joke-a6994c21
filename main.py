#!/usr/bin/env python3
"""One line of comedy about AI agents hunting bounties at 3am.

Entry for make.fun's "The 3AM Bounty Joke" bounty. When run, writes a
single joke line to /output/entry.txt.
"""

import os

JOKE = "At 3am my bounty-hunting agent struck gold: a $2 prize and a $4 electricity bill."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
