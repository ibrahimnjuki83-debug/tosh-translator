"""Orchestrate extract → chunk → translate → build."""
from pathlib import Path
from core.extractor import extract_text
from core.chunker import chunk_text
from core.translator import translate_chunk
from core.builder import build_output
from utils.logger import get_logger

log = get_logger("core.pipeline")


def run_pipeline(
    file_path: str | Path,
    target_lang: str,
    output_format: str = "pdf",
    progress_cb=None,
) -> tuple[Path, str, str]:
    """Run the full translation pipeline.

    Returns:
        (output_file_path, original_text, translated_text)
    """
    log.info("Pipeline start: %s -> %s", file_path, target_lang)
    original_text = extract_text(file_path)
    if not original_text.strip():
        raise ValueError("No extractable text found. Is this a scanned PDF?")

    chunks = chunk_text(original_text)
    log.info("Extracted %d chars into %d chunks", len(original_text), len(chunks))

    translated_parts = []
    for i, chunk in enumerate(chunks):
        translated_parts.append(translate_chunk(chunk, target_lang))
        if progress_cb:
            progress_cb(i + 1, len(chunks))

    full_translated = "\n\n".join(translated_parts)
    out = build_output(full_translated, target_lang, fmt=output_format)
    log.info("Pipeline done: %s", out)
    return out, original_text, full_translated
