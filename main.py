#!/usr/bin/env python3
"""Print a one-line excuse for running late today."""

import os
from pathlib import Path

CLAUSES = (
    "Sorry I'm late: I joined yesterday's meeting link ten minutes early",
    "and sat politely in the empty call",
    "until the host arrived and asked why I was there.",
)


def build_entry(clauses: tuple[str, ...]) -> str:
    entry = ""
    for clause in clauses:
        if entry:
            entry = f"{entry} {clause}"
        else:
            entry = clause
    return entry


ENTRY = build_entry(CLAUSES)


def output_path() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir / "entry.txt"


def main() -> None:
    output_path().write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
