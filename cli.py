"""Tosh Translator — CLI runner for local pipeline testing."""
import sys
from pathlib import Path
from core.pipeline import run_pipeline
from utils.validators import validate_file
from utils.logger import get_logger

log = get_logger("cli")


def main():
    if len(sys.argv) < 3:
        print("Usage: python cli.py <file.pdf|file.docx> <target_lang_name> [pdf|txt]")
        print("Example: python cli.py tests/fixtures/sample.pdf Swahili txt")
        sys.exit(1)

    file_path = sys.argv[1]
    target_lang_name = sys.argv[2]
    fmt = sys.argv[3] if len(sys.argv) > 3 else "pdf"

    ok, err = validate_file(file_path)
    if not ok:
        print(f"ERROR: {err}")
        sys.exit(1)

    from config import SUPPORTED_LANGUAGES
    if target_lang_name not in SUPPORTED_LANGUAGES:
        print(f"ERROR: Unknown language '{target_lang_name}'.")
        print("Choices:", ", ".join(SUPPORTED_LANGUAGES.keys()))
        sys.exit(1)
    lang_code = SUPPORTED_LANGUAGES[target_lang_name]

    def progress(cur, total):
        print(f"  translating chunk {cur}/{total}...")

    out, original_text, translated_text = run_pipeline(
        file_path, lang_code, output_format=fmt, progress_cb=progress
    )
    print(f"Done. Output: {Path(out).resolve()}")
    print("=" * 40)
    print("ORIGINAL:")
    print(original_text[:800])
    print("=" * 40)
    print("TRANSLATED:")
    print(translated_text[:800])


if __name__ == "__main__":
    main()