"""Extract plain text from PDF and DOCX files."""
from pathlib import Path
import importlib

pdfplumber = importlib.import_module("pdfplumber")
docx = importlib.import_module("docx")
Document = docx.Document

from config import MAX_PDF_PAGES
from utils.logger import get_logger

log = get_logger("core.extractor")


def extract_pdf(path: str | Path) -> str:
    pages_text = []
    with pdfplumber.open(str(path)) as pdf:
        total = len(pdf.pages)
        if total > MAX_PDF_PAGES:
            log.warning("PDF has %d pages; truncating to %d", total, MAX_PDF_PAGES)
        for page in pdf.pages[:MAX_PDF_PAGES]:
            text = page.extract_text() or ""
            pages_text.append(text)
    return "\n\n".join(pages_text).strip()


def extract_docx(path: str | Path) -> str:
    doc = Document(str(path))
    parts = [p.text for p in doc.paragraphs if p.text.strip()]
    # Also pull text from tables
    for table in doc.tables:
        for row in table.rows:
            cells = [c.text.strip() for c in row.cells if c.text.strip()]
            if cells:
                parts.append(" | ".join(cells))
    return "\n\n".join(parts).strip()


def extract_text(path: str | Path) -> str:
    p = Path(path)
    if p.suffix.lower() == ".pdf":
        return extract_pdf(p)
    if p.suffix.lower() == ".docx":
        return extract_docx(p)
    raise ValueError(f"Unsupported file type: {p.suffix}")