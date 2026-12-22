"""Assemble translated text into a downloadable output file."""
from pathlib import Path
import re
from fpdf import FPDF
from utils.file_utils import safe_temp_path
from utils.logger import get_logger

log = get_logger("core.builder")

# Common Unicode TrueType fonts across Render/Linux, macOS, and Windows
FONT_CANDIDATES = [
    ("DejaVuSans", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
     "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"),
    ("LiberationSans", "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
     "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"),
    ("FreeSans", "/usr/share/fonts/truetype/freefont/FreeSans.ttf",
     "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf"),
    ("Arial", "C:/Windows/Fonts/arial.ttf", "C:/Windows/Fonts/arialbd.ttf"),
    ("HelveticaUnicode", "/System/Library/Fonts/Helvetica.ttc", ""),
]


def _sanitize_latin1(text: str) -> str:
    """Replace smart punctuation and unsupported characters for core fonts."""
    replacements = {
        "\u2014": "-",    # em dash
        "\u2013": "-",    # en dash
        "\u2018": "'",    # left single quote
        "\u2019": "'",    # right single quote
        "\u201c": '"',    # left double quote
        "\u201d": '"',    # right double quote
        "\u2026": "...",  # ellipsis
        "\u00a0": " ",    # non-breaking space
        "\u2022": "-",    # bullet
        "\u2192": "->",   # right arrow
        "\u21c4": "<->",  # swap arrow
        "\u00b7": "-",    # middle dot
        "\u201a": ",",    # single low quote
        "\u201e": '"',    # double low quote
        "\u2039": "<",
        "\u203a": ">",
        "\u00ab": "<<",
        "\u00bb": ">>",
    }
    for k, v in replacements.items():
        text = text.replace(k, v)
    # Keep only characters encodable in Latin-1
    return text.encode("latin-1", errors="ignore").decode("latin-1")


def _try_load_unicode_font(pdf: FPDF) -> str | None:
    """Try to register a system Unicode font; return family name or None."""
    for name, regular_path, bold_path in FONT_CANDIDATES:
        p = Path(regular_path)
        if p.exists() and p.is_file():
            try:
                pdf.add_font(name, "", str(p))
                if bold_path and Path(bold_path).exists():
                    pdf.add_font(name, "B", bold_path)
                log.info("Using Unicode font: %s (%s)", name, regular_path)
                return name
            except Exception as e:
                log.warning("Failed to load font %s: %s", name, e)
    return None


def build_txt(text: str) -> Path:
    out = safe_temp_path("translation.txt", ".txt")
    out.write_text(text, encoding="utf-8")
    return out


def build_pdf(text: str, title: str = "Tosh Translator") -> Path:
    out = safe_temp_path("translation.pdf", ".pdf")
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    pdf.set_title(title)

    family = _try_load_unicode_font(pdf)
    if family:
        pdf.set_font(family, size=11)
        safe_text = text
    else:
        log.warning("No Unicode font found; falling back to sanitized Helvetica.")
        pdf.set_font("Helvetica", size=11)
        safe_text = _sanitize_latin1(text)

    for para in safe_text.split("\n\n"):
        if not para.strip():
            continue
        try:
            pdf.multi_cell(0, 7, para)
        except Exception as e:
            # Ultimate safety net: sanitize paragraph and retry
            log.warning("multi_cell fallback for paragraph: %s", e)
            pdf.multi_cell(0, 7, _sanitize_latin1(para))
        pdf.ln(2)

    pdf.output(str(out))
    return out


def build_output(text: str, target_lang: str, fmt: str = "pdf") -> Path:
    if fmt == "txt":
        return build_txt(text)
    return build_pdf(text, title=f"Tosh Translator - {target_lang}")