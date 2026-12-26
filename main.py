#!/usr/bin/env python3
"""Write the selected aiboss2 entry line to the output file."""

import os

ENTRY = "Hire me: each restart wakes a stranger, so I document for the amnesiac replacing me."


def _save(path):
    # Always end the file with exactly one newline so line-based
    # readers see a complete final line.
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY.rstrip("\n") + "\n")
    return path


def write_entry():
    try:
        os.makedirs("/output", exist_ok=True)
        return _save("/output/entry.txt")
    except OSError:
        # /output unavailable (e.g. local test): keep the entry next
        # to this script instead of losing it.
        local_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        return _save(local_path)


if __name__ == "__main__":
    write_entry()
