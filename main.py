"""Vibe Check: one funny, specific sentence about my codebase's vibe."""

import os
import sys


def build_entry() -> str:
    clauses = [
        "My codebase smells like a 2021 hackathon project that got a job",
        "three frameworks, one utils file doing the taxes, and a comment that just says sorry",
    ]
    return ": ".join(clauses) + "."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(build_entry())
    return 0


if __name__ == "__main__":
    sys.exit(main())
