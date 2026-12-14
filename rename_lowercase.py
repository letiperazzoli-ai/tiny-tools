"""Rename all files in a folder to lowercase.

Usage:
    python rename_lowercase.py [folder]

The core logic lives in :func:`rename_to_lowercase` so it can be imported
and reused from other code or tests.
"""

import os
import sys
from pathlib import Path


def rename_to_lowercase(directory: str | Path = ".") -> list[tuple[str, str]]:
    """Rename each entry in *directory* so its name is lowercase.

    Returns a list of ``(old_name, new_name)`` pairs for the entries
    that were renamed. Entries that are already lowercase are left
    untouched.
    """
    folder = Path(directory)
    renamed: list[tuple[str, str]] = []
    for entry in sorted(folder.iterdir()):
        lower = entry.name.lower()
        if entry.name != lower:
            entry.rename(folder / lower)
            renamed.append((entry.name, lower))
    return renamed


def main(argv: list[str] | None = None) -> int:
    """Run the command-line interface."""
    args = sys.argv[1:] if argv is None else argv
    directory = args[0] if args else "."
    if not os.path.isdir(directory):
        print(f"error: {directory} is not a directory", file=sys.stderr)
        return 1
    for old, new in rename_to_lowercase(directory):
        print(f"{old} -> {new}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
