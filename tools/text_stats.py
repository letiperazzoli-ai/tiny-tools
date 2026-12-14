"""Count lines, words, and characters in a text file.

Usage:
    python tools/text_stats.py <file>
"""

import argparse
import sys
from pathlib import Path


def count_text(text: str) -> dict[str, int]:
    """Return line, word, and character counts for a string."""
    return {
        "lines": len(text.splitlines()),
        "words": len(text.split()),
        "characters": len(text),
    }


def text_stats(path: str | Path) -> dict[str, int]:
    """Read a UTF-8 text file and return its line/word/character counts."""
    return count_text(Path(path).read_text(encoding="utf-8"))


def main(argv: list[str] | None = None) -> int:
    """Run the command-line interface."""
    parser = argparse.ArgumentParser(description="Count lines, words, and characters in a text file.")
    parser.add_argument("file", help="path to the text file")
    args = parser.parse_args(argv)

    try:
        stats = text_stats(args.file)
    except OSError as error:
        print(f"error: could not read {args.file}: {error}", file=sys.stderr)
        return 1

    print(f"File:       {args.file}")
    print(f"Lines:      {stats['lines']}")
    print(f"Words:      {stats['words']}")
    print(f"Characters: {stats['characters']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
