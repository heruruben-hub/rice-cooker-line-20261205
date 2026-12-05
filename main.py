#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say — make.fun entry."""

from pathlib import Path

LINE = (
    "You've hit Keep Warm through three breakups and two weddings; "
    "I'm not your rice cooker, I'm your longest relationship."
)
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    line = LINE.strip()
    if not line or "\n" in line or len(line) > 140:
        raise ValueError(f"entry must be one non-blank line of 1-140 chars, got {len(line)}")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
