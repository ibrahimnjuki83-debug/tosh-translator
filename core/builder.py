"""Assemble translated text into a downloadable output file."""
import importlib
from pathlib import Path
from fpdf import FPDF  # type: ignore[import-untyped]
from config import OUTPUT_DIR
from utils.file_utils import safe_temp_path
from utils.logger import get_logger

log = get_logger("core.builder")


def build_txt(text: str) -> Path:
    out = safe_temp_path("translation.txt", ".txt")
    out.write_text(text, encoding="utf-8")
    return out


def build_pdf(text: str, title: str = "Tosh Translator") -> Path:
    out = safe_temp_path("translation.pdf", ".pdf")
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    # Use built-in Helvetica; good for Latin scripts incl. Swahili
    pdf.set_font("Helvetica", size=11)
    pdf.set_title(title)
    for para in text.split("\n\n"):
        pdf.multi_cell(0, 7, para)
        pdf.ln(2)
    pdf.output(str(out))
    return out


def build_output(text: str, target_lang: str, fmt: str = "pdf") -> Path:
    if fmt == "txt":
        return build_txt(text)
    return build_pdf(text, title=f"Tosh Translator — {target_lang}")