# SPDX-License-Identifier: MIT
"""Write one funny first-text-from-mom line to entry.txt."""

import os

LINE = (
    "Hi sweetie, this is your moth. *mother. Dinner Sunday, "
    "bring the nice girl. How do I leave this group chat?"
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"{len(LINE)} chars -> {out}")


if __name__ == "__main__":
    main()
