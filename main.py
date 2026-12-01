#!/usr/bin/env python3
"""Write the one-line cat hotel review to /output/entry.txt."""

import os

LINE = "1 star. The manager keeps closing the bathroom door for privacy even though I am supposed to supervise all of the plumbing in this hotel."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
