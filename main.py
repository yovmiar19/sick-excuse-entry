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
    """Return the line if it satisfies the 1-160 single-line gate.

    The bounty counts every character, so stray leading/trailing
    whitespace would waste budget and could read as a second line
    after grading normalisation; reject it rather than trimming,
    so the submitted text is exactly what was reviewed.
    """
    if not line.strip():
        raise ValueError("entry line is empty or only whitespace")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("entry must be a single line without tabs")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters; must be 1-{MAX_CHARS}"
        )
    return line


def main() -> int:
    line = validate(LINE)
    out_path = os.environ.get("MAKEFUN_OUTPUT") or "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out_path))
    try:
        os.makedirs(parent, exist_ok=True)
        # Write atomically via a sibling temp file so a grader never
        # observes a half-written entry; explicit utf-8 and newline=""
        # keep the bytes exactly the 89 reviewed characters.
        tmp_path = out_path + ".tmp"
        with open(tmp_path, "w", encoding="utf-8", newline="") as fh:
            fh.write(line)
        os.replace(tmp_path, out_path)
    except OSError as exc:
        raise SystemExit(f"cannot write entry to {out_path}: {exc}") from exc
    return 0


if __name__ == "__main__":
    sys.exit(main())
