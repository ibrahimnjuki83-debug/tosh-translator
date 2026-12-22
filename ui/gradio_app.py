"""Tosh Translator — Gradio Blocks UI (Polished Blue/Amber Edition)."""
import inspect
import time
from pathlib import Path
import gradio as gr

from config import (
    APP_NAME,
    APP_TAGLINE,
    APP_VERSION,
    SUPPORTED_LANGUAGES,
    DEFAULT_TARGET_LANGUAGE,
)
from core.pipeline import run_pipeline
from tasks.manager import create_task, get_task, update_progress, run_in_background
from tasks.models import TaskStatus
from ui.components import (
    CUSTOM_CSS,
    topbar_html,
    welcome_html,
    lang_header_html,
    bottom_bar_html,
    developer_footer_html,
)
from utils.file_utils import safe_temp_path, cleanup
from utils.validators import validate_file, validate_language
from utils.logger import get_logger

log = get_logger("ui.gradio_app")

MAX_WAIT_SECONDS = 300
QUICK_LANGS = ["Swahili", "English", "Chinese (Simplified)", "French", "Arabic"]


# ---------- Gradio 5 / 6 Textbox compatibility ----------
def _textbox_copy_kwargs() -> dict:
    """Return copy-button kwargs supported by the installed Gradio version."""
    try:
        params = inspect.signature(gr.Textbox.__init__).parameters
        if "show_copy_button" in params:
            return {"show_copy_button": True}
        if "buttons" in params:
            return {"buttons": ["copy"]}
    except Exception:
        pass
    return {}


# ---------- Dynamic HTML helpers ----------
def _progress_html(pct: int, label: str) -> str:
    pct = max(0, min(100, int(pct)))
    return f"""
    <div style="display:flex;flex-direction:column;gap:8px;padding:4px 0;">
      <div style="display:flex;justify-content:space-between;font-size:0.92rem;font-weight:700;color:#0f172a;">
        <span>⏳ {label}</span>
        <span style="color:#0052cc;font-weight:800;">{pct}%</span>
      </div>
      <div style="height:10px;border-radius:999px;background:#bfdbfe;overflow:hidden;">
        <div style="height:100%;width:{pct}%;border-radius:999px;
          background:linear-gradient(90deg,#0077ff,#ff9900);
          transition:width 0.35s ease;"></div>
      </div>
    </div>
    """


def _ready_html(message: str = "Ready when you are. Upload a PDF or DOCX to begin.") -> str:
    return f"""
    <div style="display:flex;align-items:center;gap:8px;font-size:0.96rem;font-weight:700;color:#0f172a;">
      <span style="font-size:1.15rem;">📄</span>
      <span>{message}</span>
    </div>
    """


def _success_html(lang_name: str, original: str, translated: str) -> str:
    return f"""
    <div style="display:flex;flex-direction:column;gap:6px;">
      <div style="display:flex;align-items:center;gap:8px;font-size:1rem;font-weight:800;color:#065f46;">
        <span style="font-size:1.2rem;">✅</span>
        <span>Translation complete ({lang_name})</span>
      </div>
      <div style="height:10px;border-radius:999px;background:#bfdbfe;overflow:hidden;">
        <div style="height:100%;width:100%;border-radius:999px;
          background:linear-gradient(90deg,#0077ff,#ff9900);"></div>
      </div>
      <div style="font-size:0.88rem;color:#334155;font-weight:600;margin-top:2px;">
        Original: {len(original):,} chars · Translated: {len(translated):,} chars
      </div>
    </div>
    """


def _error_html(message: str) -> str:
    return f"""
    <div style="display:flex;align-items:center;gap:8px;font-size:0.95rem;font-weight:700;
      color:#991b1b;background:#fee2e2;border:1px solid #fca5a5;
      padding:10px 12px;border-radius:10px;">
      <span style="font-size:1.15rem;">⚠️</span>
      <span>{message}</span>
    </div>
    """


def _file_meta_html(file) -> str:
    if file is None:
        return ""
    p = Path(file.name if hasattr(file, "name") else str(file))
    if not p.exists():
        return ""
    size_kb = p.stat().st_size / 1024
    return f"""
    <div style="font-size:0.86rem;color:#0f172a;font-weight:600;">
      📎 <b>{p.name}</b> · {size_kb:.1f} KB
    </div>
    """


def _friendly_error_text(err: str) -> str:
    low = err.lower()
    if "no extractable text" in low or "scanned" in low:
        return (
            "This PDF appears to be a scanned image with no selectable text. "
            "Try a text-based PDF or a DOCX file."
        )
    if "outside the range of characters supported" in low or "helvetica" in low:
        return (
            "The translated text contains special characters that could not be rendered in PDF. "
            "Please switch Output Format to TXT and try again."
        )
    return err


# ---------- Background worker ----------
def _run_task(task_id: str, input_path: str, target_lang: str, fmt: str):
    def cb(current: int, total: int):
        update_progress(task_id, current, total)

    try:
        out_path, original_text, translated_text = run_pipeline(
            input_path,
            target_lang,
            output_format=fmt,
            progress_cb=cb,
        )
    except ValueError as e:
        raise RuntimeError(_friendly_error_text(str(e)))
    finally:
        cleanup(input_path)

    return str(out_path), original_text, translated_text


# ---------- Event handler ----------
def on_submit(file, target_lang_name, output_format):
    if file is None:
        yield _error_html("Please upload a PDF or DOCX file first."), "", "", None
        return

    file_path = file.name if hasattr(file, "name") else str(file)

    ok, err = validate_file(file_path)
    if not ok:
        yield _error_html(err), "", "", None
        return

    ok, err = validate_language(target_lang_name)
    if not ok:
        yield _error_html(err), "", "", None
        return

    lang_code = SUPPORTED_LANGUAGES[target_lang_name]

    input_path = safe_temp_path(file_path)
    Path(input_path).write_bytes(Path(file_path).read_bytes())

    task_id = create_task(
        meta={"target": lang_code, "lang_name": target_lang_name, "fmt": output_format}
    )
    run_in_background(task_id, _run_task, str(input_path), lang_code, output_format)

    yield _progress_html(0, f"Starting translation to {target_lang_name}…"), "", "", None

    last_pct = -1
    for elapsed in range(MAX_WAIT_SECONDS):
        t = get_task(task_id)
        if t is None:
            yield _error_html("Task state lost (service restarted)."), "", "", None
            return

        if t.status == TaskStatus.DONE:
            out_path, original_text, translated_text = t.result
            yield (
                _success_html(target_lang_name, original_text, translated_text),
                original_text,
                translated_text,
                out_path,
            )
            return

        if t.status == TaskStatus.FAILED:
            yield _error_html(f"Translation failed: {_friendly_error_text(t.error)}"), "", "", None
            return

        if t.total > 0:
            pct = int(100 * t.progress / t.total)
            if pct != last_pct:
                last_pct = pct
                yield (
                    _progress_html(pct, f"Translating chunk {t.progress} of {t.total}…"),
                    "",
                    "",
                    None,
                )
        else:
            if elapsed % 2 == 0:
                yield (
                    _progress_html(5, "Extracting text from document…"),
                    "",
                    "",
                    None,
                )

        time.sleep(1)

    yield _error_html("Timed out after 5 minutes. Try a smaller file."), "", "", None


def _reset_all():
    return (
        _ready_html("Cleared. Upload a new PDF or DOCX to begin."),
        "",
        "",
        None,
        "",
    )


# ---------- UI Builder ----------
def build_ui() -> gr.Blocks:
    copy_kwargs = _textbox_copy_kwargs()

    with gr.Blocks(
        css=CUSTOM_CSS,
        title=APP_NAME,
        theme=gr.themes.Base(primary_hue="blue", secondary_hue="orange"),
    ) as demo:
        gr.HTML(topbar_html(APP_NAME, APP_TAGLINE))

        with gr.Row(equal_height=True):
            # Left onboarding column
            with gr.Column(scale=3):
                gr.HTML(welcome_html())

            # Right workspace column
            with gr.Column(scale=7, elem_classes="tosh-card"):
                lang_banner = gr.HTML(
                    lang_header_html("Document", DEFAULT_TARGET_LANGUAGE)
                )

                file_in = gr.File(
                    label="Source Document (PDF or DOCX)",
                    file_types=[".pdf", ".docx"],
                    type="filepath",
                    elem_classes="tosh-dropzone",
                )

                file_meta = gr.HTML("", elem_classes="tosh-meta")

                with gr.Row():
                    lang_in = gr.Dropdown(
                        choices=list(SUPPORTED_LANGUAGES.keys()),
                        value=DEFAULT_TARGET_LANGUAGE,
                        label="Target Language",
                    )
                    fmt_in = gr.Radio(
                        choices=["pdf", "txt"],
                        value="pdf",
                        label="Output Format",
                    )

                quick_langs = gr.Radio(
                    choices=[l for l in QUICK_LANGS if l in SUPPORTED_LANGUAGES],
                    value=DEFAULT_TARGET_LANGUAGE,
                    label="⚡ Quick target language",
                )

                with gr.Row():
                    btn = gr.Button(
                        "⇄ Translate Document",
                        variant="primary",
                        elem_classes="tosh-cta",
                    )
                    clear_btn = gr.Button(
                        "✕ Reset",
                        variant="secondary",
                        elem_classes="tosh-reset",
                    )

                status_out = gr.HTML(_ready_html(), elem_classes="tosh-status")

                with gr.Row():
                    original_out = gr.Textbox(
                        label="📄 Original Text",
                        placeholder="Extracted source text will appear here…",
                        lines=10,
                        max_lines=16,
                        interactive=False,
                        elem_classes="tosh-output-box",
                        **copy_kwargs,
                    )
                    text_out = gr.Textbox(
                        label="🌍 Translated Text",
                        placeholder="Translated text will appear here…",
                        lines=10,
                        max_lines=16,
                        interactive=False,
                        elem_classes="tosh-output-box",
                        **copy_kwargs,
                    )

                file_out = gr.File(
                    label="⬇️ Download Translated File",
                    interactive=False,
                )

        gr.HTML(bottom_bar_html())
        gr.HTML(developer_footer_html())

        lang_in.change(
            fn=lambda lang: lang_header_html("Document", lang),
            inputs=[lang_in],
            outputs=[lang_banner],
        )

        quick_langs.change(
            fn=lambda lang: (lang, lang_header_html("Document", lang)),
            inputs=[quick_langs],
            outputs=[lang_in, lang_banner],
        )

        file_in.change(
            fn=lambda f: (
                _ready_html("File uploaded. Click Translate to start."),
                "",
                "",
                None,
                _file_meta_html(f),
            ),
            inputs=[file_in],
            outputs=[status_out, original_out, text_out, file_out, file_meta],
        )

        clear_btn.click(
            fn=_reset_all,
            inputs=[],
            outputs=[status_out, original_out, text_out, file_out, file_meta],
        )

        btn.click(
            fn=on_submit,
            inputs=[file_in, lang_in, fmt_in],
            outputs=[status_out, original_out, text_out, file_out],
        )

    return demo