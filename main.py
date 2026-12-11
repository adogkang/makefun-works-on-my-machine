"""Entry for the make.fun bounty in repo makefun-works-on-my-machine:
"It Works on My Machine: One Line Excuse".
Writes the one-line entry to /output/entry.txt.
"""

import os

LINE = (
    "It works on my machine. The CEO watched it fail at 9:04 because "
    "prod runs in UTC and my laptop thinks it's still yesterday."
)


def main() -> None:
    # Bounty gate: one line, 1-200 characters.
    assert "\n" not in LINE and 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
