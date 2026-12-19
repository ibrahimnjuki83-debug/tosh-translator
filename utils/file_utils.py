"""Safe temp file handling for uploads and outputs."""
import os
import uuid
from pathlib import Path
from config import OUTPUT_DIR

# Ensure output dir exists at import time
Path(OUTPUT_DIR).mkdir(parents=True, exist_ok=True)


def safe_temp_path(original_name: str, suffix: str | None = None) -> Path:
    """Create a unique temp path preserving the original extension."""
    ext = suffix or Path(original_name).suffix
    return Path(OUTPUT_DIR) / f"{uuid.uuid4().hex}{ext}"


def cleanup(path: str | Path) -> None:
    try:
        Path(path).unlink(missing_ok=True)
    except OSError:
        pass