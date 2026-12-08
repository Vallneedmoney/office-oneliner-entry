#!/usr/bin/env python3
"""The Office One-Liner Open entry.

Writes one short joke about office life to /output/entry.txt.
Standard library only; deterministic output.
"""

import os

LINE = (
    "I told the new intern the third-floor printer is haunted, "
    "and Legal now wants a séance before approving the replacement toner."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
