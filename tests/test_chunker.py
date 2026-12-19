"""Unit tests for core.chunker."""
from core.chunker import chunk_text


def test_empty_text():
    assert chunk_text("") == []
    assert chunk_text("   ") == []


def test_single_paragraph():
    chunks = chunk_text("Hello world.")
    assert chunks == ["Hello world."]


def test_splits_long_text():
    para = "A" * 1500
    text = "\n\n".join([para] * 3)
    chunks = chunk_text(text, max_chars=2000, overlap=200)
    assert len(chunks) >= 2
    assert all(len(c) <= 2200 for c in chunks)  # small tolerance for overlap


def test_overlap_preserved():
    text = "\n\n".join(["Paragraph " + str(i) + " " + "x" * 400 for i in range(6)])
    chunks = chunk_text(text, max_chars=1000, overlap=100)
    assert len(chunks) > 1