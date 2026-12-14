"""Rename all files in a folder to lowercase.

Usage:
    python rename_lowercase.py [folder]
"""

import os
import sys


def rename_lowercase(folder="."):
    """Rename each file in folder so its name is lowercase."""
    for name in os.listdir(folder):
        lower = name.lower()
        if name != lower:
            os.rename(os.path.join(folder, name), os.path.join(folder, lower))
            print(f"{name} -> {lower}")


if __name__ == "__main__":
    rename_lowercase(sys.argv[1] if len(sys.argv) > 1 else ".")
