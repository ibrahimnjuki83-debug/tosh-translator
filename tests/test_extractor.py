"""Unit tests for core.extractor."""
from pathlib import Path
import unittest
from core.extractor import extract_text

FIXTURES = Path(__file__).parent / "fixtures"


class ExtractorTests(unittest.TestCase):
    def test_extract_pdf(self):
        pdf = FIXTURES / "sample.pdf"
        if not pdf.exists():
            self.skipTest("sample.pdf not present")
        text = extract_text(pdf)
        self.assertIsInstance(text, str)
        self.assertGreater(len(text), 0)

    def test_extract_docx(self):
        docx = FIXTURES / "sample.docx"
        if not docx.exists():
            self.skipTest("sample.docx not present")
        text = extract_text(docx)
        self.assertIsInstance(text, str)
        self.assertGreater(len(text), 0)

    def test_unsupported_extension(self):
        with self.assertRaises(ValueError):
            extract_text("file.txt")


if __name__ == "__main__":
    unittest.main()