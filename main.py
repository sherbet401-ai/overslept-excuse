"""Writes this entry's one line to /output/entry.txt."""
import os

LINE = "I overslept because I was dreaming I was early, and I didn't want to ruin it."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
