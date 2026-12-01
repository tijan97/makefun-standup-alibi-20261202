#!/usr/bin/env python3
"""Standup Alibi Sprint entry.

Writes one funny one-line excuse for missing the morning standup
meeting to /output/entry.txt (UTF-8, 1-180 chars).
"""
import os

LINE = "My fridge held my coffee hostage until I updated its firmware, so I missed standup negotiating with a kitchen appliance."


def _check_gate(text):
    """Mirror the competition gate: UTF-8, 1-180 chars, not only whitespace."""
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 180, "entry must be 1-180 characters"
    assert text.strip().endswith("."), "entry must be a single sentence"


def main():
    _check_gate(LINE)
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
