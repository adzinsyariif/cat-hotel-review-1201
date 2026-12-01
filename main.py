#!/usr/bin/env python3
"""Write the one-line cat hotel review to /output/entry.txt."""

import os

LINE = "★☆☆☆☆ Manager locks the bathroom door for 'privacy.' Sir, I supervise all plumbing here. Safety violation."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
