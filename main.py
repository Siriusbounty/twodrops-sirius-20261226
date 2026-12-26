#!/usr/bin/env python3
"""Two Drops Left — a polite passive-aggressive note for the office coffee machine.

Angle: auction catalogue. The last two drops are the closing lot, generously
donated by whoever drank the rest; the winning bidder's prize is brewing a
fresh pot. Family-friendly, one line, instant sting.
"""

import os

LINE = (
    "Going once, going twice — two drops left, generously donated by "
    "whoever drank the rest. Sold to the next person, who will now brew "
    "a fresh pot. Thank you!"
)


def main() -> None:
    assert len(LINE) <= 180, f"line too long: {len(LINE)} chars"
    assert "\n" not in LINE, "entry must be a single line"

    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Local fallback when /output is not writable (e.g. dev machine).
        out_path = os.path.join(os.getcwd(), "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")

    print(LINE)


if __name__ == "__main__":
    main()
