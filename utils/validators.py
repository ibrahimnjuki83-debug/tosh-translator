"""Input validation for uploads and language selection."""
from pathlib import Path
from config import MAX_FILE_SIZE_MB, SUPPORTED_LANGUAGES

ALLOWED_EXTENSIONS = {".pdf", ".docx"}


def validate_file(path: str | Path) -> tuple[bool, str]:
    p = Path(path)
    if not p.exists():
        return False, "File not found."
    if p.suffix.lower() not in ALLOWED_EXTENSIONS:
        return False, f"Unsupported file type '{p.suffix}'. Use PDF or DOCX."
    size_mb = p.stat().st_size / (1024 * 1024)
    if size_mb > MAX_FILE_SIZE_MB:
        return False, f"File is {size_mb:.1f} MB; limit is {MAX_FILE_SIZE_MB} MB."
    if size_mb == 0:
        return False, "File is empty."
    return True, ""


def validate_language(target_lang: str) -> tuple[bool, str]:
    if target_lang not in SUPPORTED_LANGUAGES:
        return False, f"Unsupported language '{target_lang}'."
    return True, ""