"""Write a single 3 A.M. text message from a cat to /output/entry.txt."""

import os

MAX_CHARS = 120

LINE = (
    "3:04 a.m. update: the water in my bowl is from yesterday, "
    "which legally makes it soup. i will not be eating soup."
).strip()


def main() -> None:
    """Write the one-line entry, falling back to the current directory."""
    # Guard the competition rules before writing anything.
    assert LINE, "entry line must not be empty"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, max {MAX_CHARS}"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
