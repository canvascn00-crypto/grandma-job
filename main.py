#!/usr/bin/env python3
"""Explain a modern job to grandma in one sentence (<=25 words)."""
import os
from pathlib import Path

ENTRY = (
    "Grandma, I'm a content moderator: I sweep the internet like "
    "the village square, except the litter argues back."
)


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
