#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes a single brutally honest 'Restart Required to Install Updates'
popup line to /output/entry.txt (1-199 chars, UTF-8, one line).
Deterministic: the same line on every run, no input, no network.
"""
import os

LINE = (
    "Restart required: your 40 unsaved tabs, 3 hours of unsaved work, "
    "and the document you swore you'd save later are about to die. "
    "Restarting in 15 minutes \u2014 mid-sentence, obviously. "
    "You're welcome."
)


def main() -> None:
    os.umask(0o022)
    line = LINE
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 199, f"entry must be 1-199 chars, got {len(line)}"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    os.chmod(path, 0o644)
    # Verify the write landed intact: read back and compare exactly.
    # A truncated or failed write must not pass silently.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == line, "entry.txt content mismatch after write"


if __name__ == "__main__":
    main()
