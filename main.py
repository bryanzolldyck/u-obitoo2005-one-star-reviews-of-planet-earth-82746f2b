#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth: writes one 1-star review line."""

import os

LINE = "One star. Lovely views, but the roof leaks, the heating's broken, and the landlord hasn't answered an email in 4.5 billion years."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
