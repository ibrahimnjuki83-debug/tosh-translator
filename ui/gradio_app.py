"""Tosh Translator — Gradio Blocks UI (Blue/Amber Portable Translator theme)."""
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
)
from utils.file_utils import safe_temp_path, cleanup
from utils.validators import validate_file, validate_language
from utils.logger import get_logger

log = get_logger("ui.gradio_app")

MAX_WAIT_SECONDS = 300  # 5-minute cap to avoid infinite polling


# ---------- Dynamic HTML progress bar ----------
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


def _success_html(lang_name: str) -> str:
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
        Your translated file is ready below. Click to download.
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

# ---------- Background worker ----------
def _run_task(task_id: str, input_path: str, target_lang: str, fmt: str) -> str:
    def cb(current: int, total: int):
        update_progress(task_id, current, total)

    out = run_pipeline(
        input_path,
        target_lang,
        output_format=fmt,
        progress_cb=cb,
    )
    cleanup(input_path)
    return str(out)


# ---------- Event handler (generator for live updates) ----------
def on_submit(file, target_lang_name, output_format, last_status):
    """Validate upload, run translation asynchronously, yield live progress."""
    if file is None:
        msg = _error_html("Please upload a PDF or DOCX file first.")
        yield msg, None, msg
        return

    # Gradio 4/5 can pass either a filepath str or a FileData object
    file_path = file.name if hasattr(file, "name") else str(file)

    ok, err = validate_file(file_path)
    if not ok:
        msg = _error_html(err)
        yield msg, None, msg
        return

    ok, err = validate_language(target_lang_name)
    if not ok:
        msg = _error_html(err)
        yield msg, None, msg
        return

    lang_code = SUPPORTED_LANGUAGES[target_lang_name]

    # Copy upload to a controlled temp path
    input_path = safe_temp_path(file_path)
    Path(input_path).write_bytes(Path(file_path).read_bytes())

    task_id = create_task(
        meta={"target": lang_code, "lang_name": target_lang_name, "fmt": output_format}
    )
    run_in_background(
        task_id, _run_task, str(input_path), lang_code, output_format
    )

    # Immediate feedback
    initial = _progress_html(0, f"Starting translation to {target_lang_name}…")
    yield initial, None, initial

    last_pct = -1
    for elapsed in range(MAX_WAIT_SECONDS):
        t = get_task(task_id)
        if t is None:
            msg = _error_html("Task state was lost (service may have restarted).")
            yield msg, None, msg
            return

        if t.status == TaskStatus.DONE:
            done = _success_html(target_lang_name)
            yield done, t.result, done
            return

        if t.status == TaskStatus.FAILED:
            msg = _error_html(f"Translation failed: {t.error}")
            yield msg, None, msg
            return

        if t.total > 0:
            pct = int(100 * t.progress / t.total)
            if pct != last_pct:
                last_pct = pct
                bar = _progress_html(
                    pct, f"Translating chunk {t.progress} of {t.total}…"
                )
                yield bar, None, bar
        else:
            # Still extracting text from PDF/DOCX
            if elapsed % 2 == 0:
                bar = _progress_html(5, "Extracting text from document…")
                yield bar, None, bar

        time.sleep(1)

    timeout = _error_html("Timed out after 5 minutes. Try a smaller file.")
    yield timeout, None, timeout


# ---------- UI Builder ----------
with gr.Blocks(
    css=CUSTOM_CSS,
    title=APP_NAME,
    theme=gr.themes.Base(
        primary_hue="blue",
        secondary_hue="orange",
    ),
) as demo:
        # Hidden state to force UI refresh between consecutive runs
        last_status = gr.State("")

        gr.HTML(topbar_html(APP_NAME, APP_TAGLINE))

        with gr.Row(equal_height=True):
            # Left column: blue onboarding card
            with gr.Column(scale=3):
                gr.HTML(welcome_html())

            # Right column: translator workspace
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

                btn = gr.Button(
                    "⇄ Translate Document",
                    variant="primary",
                    elem_classes="tosh-cta",
                )

                status_out = gr.HTML(
                    _ready_html(),
                    elem_classes="tosh-status",
                )
                file_out = gr.File(
                    label="Translated File",
                    interactive=False,
                )

        gr.HTML(bottom_bar_html())

        # Live-update the source ⇄ target banner when language changes
        lang_in.change(
            fn=lambda lang: lang_header_html("Document", lang),
            inputs=[lang_in],
            outputs=[lang_banner],
        )

        # Main translate action (generator -> live progress bar)
        btn.click(
            fn=on_submit,
            inputs=[file_in, lang_in, fmt_in, last_status],
            outputs=[status_out, file_out, last_status],
        )

        # Reset status panel when a new file is uploaded
        file_in.change(
            fn=lambda: (_ready_html("File uploaded. Click Translate to start."), ""),
            inputs=[],
            outputs=[status_out, last_status],
        )

    return demo