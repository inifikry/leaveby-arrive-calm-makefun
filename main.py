"""Write the entry text to /output/entry.txt."""

import os

ENTRY_TEXT = """Leave on time without doing commute math in your head. LeaveBy counts backward from your first meeting, watches traffic and transit, and tells you the exact minute to walk out the door.
\u2022 Live leave-by countdown
\u2022 Backup routes when delays hit
\u2022 One-tap ETA for your team
Download LeaveBy and arrive calm, not apologizing."""


def main() -> None:
    if not 1 <= len(ENTRY_TEXT) <= 500 or not ENTRY_TEXT.strip():
        raise ValueError("entry text must be 1-500 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
