"""Split long text into translatable chunks with overlap."""
from config import CHUNK_MAX_CHARS, CHUNK_OVERLAP_CHARS


def chunk_text(
    text: str,
    max_chars: int = CHUNK_MAX_CHARS,
    overlap: int = CHUNK_OVERLAP_CHARS,
) -> list[str]:
    if not text.strip():
        return []
    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
    chunks: list[str] = []
    current = ""

    for para in paragraphs:
        if len(para) > max_chars:
            if current:
                chunks.append(current)
                current = ""
            remaining = para
            step = max(1, max_chars - overlap)
            while remaining:
                piece = remaining[:max_chars]
                chunks.append(piece)
                if len(remaining) <= max_chars:
                    break
                remaining = remaining[step:]
            continue
        if len(current) + len(para) + 2 <= max_chars:
            current = f"{current}\n\n{para}" if current else para
        else:
            if current:
                chunks.append(current)
            # Start new chunk with overlap tail
            tail = current[-overlap:] if current and overlap else ""
            current = f"{tail}\n\n{para}" if tail else para

    if current:
        chunks.append(current)
    return chunks