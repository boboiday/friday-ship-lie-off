#!/usr/bin/env python3
"""Friday Ship Lie-Off entry: print the line and write it to /output/entry.txt."""

import os

LINE = "It's Friday, the merge is tiny, the rollback takes one click, and Monday me has never once blamed Friday me."


def main():
    if not 1 <= len(LINE) <= 140:
        raise ValueError("entry line must be 1-140 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
