"""Employee of the Month — one-line excuse for calling in sick.

Entry for the make.fun bounty "One Line: The Funniest Excuse for
Calling in Sick" (program/v1): writes the single entry line, with no
trailing newline, to /output/entry.txt (or $MAKEFUN_OUTPUT when set,
which only helps local testing; the grader leaves it unset).
"""

import os
import sys

LINE = (
    "I'm taking a sick day today because my intrusive thoughts "
    "just won Employee of the Month."
)
MAX_CHARS = 160


def validate(line: str) -> str:
    """Return the line if it satisfies the gate, else raise."""
    if not line.strip():
        raise ValueError("entry line is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters; must be 1-{MAX_CHARS}"
        )
    return line


def main() -> int:
    line = validate(LINE)
    out_path = os.environ.get("MAKEFUN_OUTPUT") or "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
