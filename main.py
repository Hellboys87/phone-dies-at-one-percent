"""Write a one-line joke about a phone dying at 1% battery."""

import os
from pathlib import Path

JOKE = (
    "At 1% I lunge for the charger whispering 'please, stay with me' "
    "— it dies mid-'love y—'. Fair enough: I taught it how to ghost."
)
MAX_LENGTH = 140


def check_line(line):
    """Make sure the joke fits the one-line entry rules."""
    if not line.strip():
        raise ValueError("The joke must not be empty.")
    if "\n" in line or "\r" in line:
        raise ValueError("The joke must be a single line.")
    if len(line) > MAX_LENGTH:
        raise ValueError(f"The joke is {len(line)} characters; max is {MAX_LENGTH}.")
    return line


def output_directory():
    """Return the directory the entry file belongs in."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def write_entry(line, directory):
    """Create the output directory if needed and write entry.txt."""
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    return target


def main():
    line = check_line(JOKE)
    write_entry(line, output_directory())


if __name__ == "__main__":
    main()
