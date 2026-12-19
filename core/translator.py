"""Translation engine wrapper. Supports freetrans (free) and OpenRouter."""
from config import (
    TRANSLATOR_BACKEND,
    OPENROUTER_API_KEY,
    OPENROUTER_MODEL,
)
from utils.logger import get_logger

log = get_logger("core.translator")

_backend = None


def _get_freetrans():
    global _backend
    if _backend is None:
        try:
            from importlib import import_module

            freetrans = import_module("freetrans")
            SyncTranslator = getattr(freetrans, "SyncTranslator")
            _backend = SyncTranslator()
        except (ImportError, AttributeError) as exc:
            raise RuntimeError("The 'freetrans' backend is not available.") from exc
    return _backend


def _translate_freetrans(text: str, dest: str) -> str:
    tr = _get_freetrans()
    result = tr.translate(text, dest=dest)
    return result.text if hasattr(result, "text") else str(result)


def _translate_openrouter(text: str, dest: str) -> str:
    import json
    from urllib.request import Request, urlopen

    if not OPENROUTER_API_KEY:
        raise RuntimeError("OPENROUTER_API_KEY is not set.")

    payload = json.dumps({
        "model": OPENROUTER_MODEL,
        "messages": [{
            "role": "user",
            "content": (
                f"Translate the following text to language code '{dest}'. "
                "Preserve paragraph breaks. Output only the translation:\n\n"
                f"{text}"
            ),
        }],
    }).encode("utf-8")

    request = Request(
        "https://openrouter.ai/api/v1/chat/completions",
        data=payload,
        headers={
            "Authorization": f"Bearer {OPENROUTER_API_KEY}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    with urlopen(request, timeout=120) as response:
        result = json.loads(response.read().decode("utf-8"))

    return result["choices"][0]["message"]["content"].strip()


def translate_chunk(text: str, target_lang: str) -> str:
    if not text.strip():
        return ""
    try:
        if TRANSLATOR_BACKEND == "openrouter":
            return _translate_openrouter(text, target_lang)
        return _translate_freetrans(text, target_lang)
    except Exception as e:
        log.error("Translation failed: %s", e)
        return f"[TRANSLATION ERROR: {e}]\n{text}"