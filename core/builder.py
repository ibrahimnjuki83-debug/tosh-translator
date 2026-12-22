"""Assemble translated text into a downloadable output file."""
from pathlib import Path
import urllib.request
from fpdf import FPDF
from utils.file_utils import safe_temp_path
from utils.logger import get_logger

log = get_logger("core.builder")

FONT_DIR = Path(__file__).resolve().parent.parent / "fonts"
FONT_DIR.mkdir(parents=True, exist_ok=True)

DEJAVU_URLS = {
    "DejaVuSans.ttf": (
        "https://github.com/matplotlib/matplotlib/raw/main/"
        "lib/matplotlib/mpl-data/fonts/ttf/DejaVuSans.ttf"
    ),
    "DejaVuSans-Bold.ttf": (
        "https://github.com/matplotlib/matplotlib/raw/main/"
        "lib/matplotlib/mpl-data/fonts/ttf/DejaVuSans-Bold.ttf"
    ),
}


def _ensure_fonts() -> tuple[Path, Path] | None:
    regular = FONT_DIR / "DejaVuSans.ttf"
    bold = FONT_DIR / "DejaVuSans-Bold.ttf"

    for path, url in [
        (regular, DEJAVU_URLS["DejaVuSans.ttf"]),
        (bold, DEJAVU_URLS["DejaVuSans-Bold.ttf"]),
    ]:
        if not path.exists() or path.stat().st_size < 1000:
            try:
                log.info("Downloading font: %s", path.name)
                urllib.request.urlretrieve(url, str(path))
            except Exception as e:
                log.warning("Font download failed (%s): %s", path.name, e)
                return None

    if regular.exists() and regular.stat().st_size > 1000:
        return regular, bold if bold.exists() else regular
    return None


def _sanitize_latin1(text: str) -> str:
    replacements = {
        "\u2014": "-",
        "\u2013": "-",
        "\u2018": "'",
        "\u2019": "'",
        "\u201c": '"',
        "\u201d": '"',
        "\u2026": "...",
        "\u00a0": " ",
        "\u2022": "-",
        "\u2192": "->",
        "\u21c4": "<->",
    }
    for k, v in replacements.items():
        text = text.replace(k, v)
    return text.encode("latin-1", errors="ignore").decode("latin-1")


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

    fonts = _ensure_fonts()
    if fonts:
        regular, bold = fonts
        pdf.add_font("DejaVu", "", str(regular))
        if bold != regular:
            pdf.add_font("DejaVu", "B", str(bold))
        pdf.set_font("DejaVu", size=11)
        safe_text = text
    else:
        log.warning("DejaVuSans unavailable; falling back to sanitized Helvetica.")
        pdf.set_font("Helvetica", size=11)
        safe_text = _sanitize_latin1(text)

    for para in safe_text.split("\n\n"):
        if not para.strip():
            continue
        try:
            pdf.multi_cell(0, 7, para)
        except Exception as e:
            log.warning("multi_cell fallback: %s", e)
            pdf.multi_cell(0, 7, _sanitize_latin1(para))
        pdf.ln(2)

    pdf.output(str(out))
    return out


def build_output(text: str, target_lang: str, fmt: str = "pdf") -> Path:
    if fmt == "txt":
        return build_txt(text)
    return build_pdf(text, title=f"Tosh Translator - {target_lang}")