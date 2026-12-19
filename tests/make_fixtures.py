"""Generate sample.pdf and sample.docx for local testing."""
from pathlib import Path
from docx import Document
from fpdf import FPDF

FIXTURES = Path(__file__).parent / "fixtures"
FIXTURES.mkdir(parents=True, exist_ok=True)

SAMPLE_TEXT = (
    "Welcome to Tosh Translator.\n\n"
    "This is a sample document used to test the translation pipeline.\n\n"
    "It contains several paragraphs so the chunker has something to work with.\n\n"
    "Thank you for trying Tosh Translator."
)


def make_docx():
    doc = Document()
    for para in SAMPLE_TEXT.split("\n\n"):
        doc.add_paragraph(para)
    doc.save(FIXTURES / "sample.docx")


def make_pdf():
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", size=12)
    for para in SAMPLE_TEXT.split("\n\n"):
        pdf.multi_cell(0, 8, para)
        pdf.ln(3)
    pdf.output(str(FIXTURES / "sample.pdf"))


if __name__ == "__main__":
    make_docx()
    make_pdf()
    print(f"Generated fixtures in {FIXTURES}")