"""A reserve reindeer answers roll call."""
import os
from pathlib import Path

NAME_TAG = 'Santa\'s backup reindeer is "And." He bolts between Dasher and Dancer.'


def main():
    if not 1 <= len(NAME_TAG) <= 160 or len(NAME_TAG.splitlines()) != 1:
        raise ValueError("The name and joke must fit on one line of 160 characters")
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_bytes(NAME_TAG.encode("utf-8"))


if __name__ == "__main__":
    main()
