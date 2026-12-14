"""Tests for the tiny tools.

Run from the repository root with:

    python -m unittest discover -s tests -v
"""

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from rename_lowercase import rename_to_lowercase  # noqa: E402
from text_stats import count_text, text_stats  # noqa: E402


class RenameToLowercaseTests(unittest.TestCase):
    """Tests for rename_lowercase.rename_to_lowercase."""

    def test_renames_uppercase_files(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "PHOTO.JPG").write_text("x")
            (folder / "Notes.TXT").write_text("y")

            renamed = rename_to_lowercase(folder)

            self.assertEqual(sorted(renamed), [("Notes.TXT", "notes.txt"), ("PHOTO.JPG", "photo.jpg")])
            self.assertTrue((folder / "photo.jpg").exists())
            self.assertTrue((folder / "notes.txt").exists())

    def test_leaves_lowercase_files_untouched(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "already.txt").write_text("x")

            self.assertEqual(rename_to_lowercase(folder), [])
            self.assertTrue((folder / "already.txt").exists())


class TextStatsTests(unittest.TestCase):
    """Tests for text_stats.count_text and text_stats.text_stats."""

    def test_count_text(self) -> None:
        stats = count_text("hello world\nsecond line\n")
        self.assertEqual(stats, {"lines": 2, "words": 4, "characters": 24})

    def test_count_empty_text(self) -> None:
        self.assertEqual(count_text(""), {"lines": 0, "words": 0, "characters": 0})

    def test_text_stats_reads_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sample.txt"
            path.write_text("one two three\n", encoding="utf-8")
            self.assertEqual(text_stats(path), {"lines": 1, "words": 3, "characters": 14})


if __name__ == "__main__":
    unittest.main()
