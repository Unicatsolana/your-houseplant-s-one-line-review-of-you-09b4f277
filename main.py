"""Your Houseplant's One-Line Review of You.

Writes the houseplant's one-line performance review of its caretaker
to /output/entry.txt.

Python 3.13, standard library only. No network, no file reads outside
this repository, no randomness, no wall-clock. The output is a single
deterministic line with no trailing newline.
"""

from pathlib import Path

LINE = "He calls me low-maintenance, which is his word for a plant he has trained to expect nothing."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # Gate: the entry must be 1-199 characters, not only whitespace,
    # and a single line (the sealed scorer rejects anything else).
    assert 1 <= len(LINE) <= 199, "entry line must be 1-199 characters"
    assert LINE.strip(), "entry line must not be only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
