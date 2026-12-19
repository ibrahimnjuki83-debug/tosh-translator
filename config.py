"""Tosh Translator — central configuration."""
import os

try:
    from dotenv import load_dotenv  # pyright: ignore[reportMissingImports]
except ImportError:
    def load_dotenv():
        """No-op when python-dotenv is not installed."""

load_dotenv()

# ---------- Branding ----------
APP_NAME = "Tosh Translator"
APP_TAGLINE = "Upload a PDF or DOCX. Get it translated — Swahili and beyond."
APP_VERSION = "0.1.0"

# ---------- Server (Render injects PORT) ----------
HOST = "0.0.0.0"
PORT = int(os.environ.get("PORT", 7860))

# ---------- Limits (tuned for Render free tier: 512 MB RAM) ----------
MAX_FILE_SIZE_MB = int(os.environ.get("MAX_FILE_SIZE_MB", 10))
MAX_PDF_PAGES = int(os.environ.get("MAX_PDF_PAGES", 50))
CHUNK_MAX_CHARS = 2000
CHUNK_OVERLAP_CHARS = 200

# ---------- Translation engine ----------
TRANSLATOR_BACKEND = os.environ.get("TRANSLATOR_BACKEND", "freetrans")
OPENROUTER_API_KEY = os.environ.get("OPENROUTER_API_KEY", "")
OPENROUTER_MODEL = os.environ.get(
    "OPENROUTER_MODEL", "meta-llama/llama-3.3-70b-instruct:free"
)

# ---------- Languages ----------
# Display name -> ISO code used by translation backends
SUPPORTED_LANGUAGES = {
    "Swahili": "sw",
    "English": "en",
    "Chinese (Simplified)": "zh-CN",
    "Chinese (Traditional)": "zh-TW",
    "Spanish": "es",
    "French": "fr",
    "Arabic": "ar",
    "Japanese": "ja",
    "German": "de",
    "Portuguese": "pt",
}

DEFAULT_TARGET_LANGUAGE = "Swahili"

# ---------- Paths ----------
OUTPUT_DIR = "outputs"