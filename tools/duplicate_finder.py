"""Find duplicate files in a directory by content hash.

Usage:
    python tools/duplicate_finder.py [directory]

Files with identical contents (same SHA-256 hash) are reported as a
duplicate group. The directory is scanned recursively and defaults to
the current directory.
"""

import argparse
import hashlib
import os
import sys
from collections import defaultdict
from pathlib import Path


def file_hash(path: Path, chunk_size: int = 65536) -> str:
    """Return the SHA-256 hex digest of a file's contents."""
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        while chunk := handle.read(chunk_size):
            digest.update(chunk)
    return digest.hexdigest()


def find_duplicates(directory: Path) -> dict[str, list[Path]]:
    """Return a mapping of content hash to duplicate file paths.

    Only hashes shared by more than one file are included.
    """
    by_hash: dict[str, list[Path]] = defaultdict(list)
    for root, _dirs, files in os.walk(directory):
        for name in files:
            path = Path(root) / name
            try:
                by_hash[file_hash(path)].append(path)
            except OSError as error:
                print(f"warning: could not read {path}: {error}", file=sys.stderr)
    return {digest: paths for digest, paths in by_hash.items() if len(paths) > 1}


def main(argv: list[str] | None = None) -> int:
    """Run the command-line interface."""
    parser = argparse.ArgumentParser(description="Find duplicate files by content hash.")
    parser.add_argument("directory", nargs="?", default=".", help="directory to scan (default: current directory)")
    args = parser.parse_args(argv)

    directory = Path(args.directory)
    if not directory.is_dir():
        print(f"error: {directory} is not a directory", file=sys.stderr)
        return 1

    duplicates = find_duplicates(directory)
    if not duplicates:
        print("No duplicate files found.")
        return 0

    for index, (digest, paths) in enumerate(sorted(duplicates.items()), start=1):
        print(f"Group {index} (sha256: {digest[:12]}...):")
        for path in sorted(paths):
            print(f"  {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
