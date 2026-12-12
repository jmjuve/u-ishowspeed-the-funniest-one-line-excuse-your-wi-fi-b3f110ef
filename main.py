#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping (<=200 chars)."""

LINE = (
    "Sorry I dropped: 23 devices, a baby monitor screaming on my channel, "
    "the neighbour microwaving fish through my wall, and you saying 'quick Zoom' \u2014 I blinked orange and faked my own death."
)
MAX_CHARS = 200


import os


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "must be a single line"
    assert LINE.strip(), "must not be only whitespace"
    assert 1 <= len(LINE) <= MAX_CHARS, f"{len(LINE)} chars exceeds gate {MAX_CHARS}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    try:
        os.makedirs("out", exist_ok=True)
        with open("out/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass
    print(LINE)
    print(f"{len(LINE)}/{MAX_CHARS} chars - gate PASS")


if __name__ == "__main__":
    main()
