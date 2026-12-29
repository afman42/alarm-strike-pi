import tempfile
import unittest
from pathlib import Path

from main import LINE, write_entry


class EntryTests(unittest.TestCase):
    def test_line_is_one_sentence(self):
        self.assertTrue(1 <= len(LINE) <= 200)
        self.assertNotIn("\n", LINE)
        self.assertEqual(LINE.count("."), 1)
        self.assertTrue(LINE.endswith("."))

    def test_two_writes_are_identical(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "entry.txt"
            write_entry(path)
            first = path.read_bytes()
            write_entry(path)
            self.assertEqual(path.read_bytes(), first)
            self.assertEqual(first, (LINE + "\n").encode("utf-8"))


if __name__ == "__main__":
    unittest.main()
