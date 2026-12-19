"""Unit tests for core.translator (network-dependent, kept light)."""
import pytest  # type: ignore[import-not-found]
from core.translator import translate_chunk


def test_empty_returns_empty():
    assert translate_chunk("", "sw") == ""


@pytest.mark.network
def test_translate_swahili():
    result = translate_chunk("Hello, how are you?", "sw")
    assert isinstance(result, str)
    assert len(result) > 0
    assert "ERROR" not in result