"""Write the one-line entry to /output/entry.txt."""

import os

LINE = (
    "The smoke alarm gave me a standing ovation 11 times in 2026, "
    "the only critic who applauded my dinners while I waved a tea towel "
    "at burning toast."
)


def main() -> None:
    # The gate accepts 1-200 UTF-8 characters; fail loudly rather than
    # ever write an out-of-range entry.
    assert 1 <= len(LINE) <= 200
    output_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
