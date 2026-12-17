"""Write the funniest one-line excuse for being late to work."""

import os

LINE = (
    "Sorry I'm late: I helped a little old lady cross the street, "
    "and she insisted on walking me back because I looked lost."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
