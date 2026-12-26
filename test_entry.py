import os
import tempfile
import unittest
from pathlib import Path

import main


class TestEntry(unittest.TestCase):
    def test_line_valid(self):
        self.assertEqual(main.validate(main.LINE), main.LINE)
        self.assertLessEqual(len(main.LINE), 200)
        self.assertNotIn("\n", main.LINE)

    def test_entry_txt_matches(self):
        text = Path(__file__).with_name("entry.txt").read_text(encoding="utf-8")
        self.assertEqual(text.strip(), main.LINE)

    def test_validate_rejects_bad(self):
        for bad in ["", "   ", "a\nb", "x" * 201, 'say "hi"', "it's"]:
            with self.assertRaises(ValueError):
                main.validate(bad)

    def test_main_writes_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            os.environ["MAKEFUN_OUTPUT_DIR"] = tmp
            try:
                main.main()
            finally:
                del os.environ["MAKEFUN_OUTPUT_DIR"]
            written = (Path(tmp) / "entry.txt").read_text(encoding="utf-8")
            self.assertEqual(written.strip(), main.LINE)


if __name__ == "__main__":
    unittest.main()
