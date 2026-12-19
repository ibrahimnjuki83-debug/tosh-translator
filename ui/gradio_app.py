"""Tosh Translator — Gradio Blocks UI."""
launch(pwa=True)
import time
from pathlib import Path

try:
    import gradio as gr  # type: ignore[import-not-found]
except ImportError as exc:
    raise ImportError(
        "Gradio is required to run the Tosh Translator UI. "
        "Install it with 'pip install gradio'."
    ) from exc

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
from ui.components import CUSTOM_CSS
from utils.file_utils import cleanup
from utils.validators import validate_file, validate_language
from utils.logger import get_logger

log = get_logger("ui.gradio_app")


def _run_task(task_id: str, input_path: str, target_lang: str, fmt: str) -> str:
    def cb(current: int, total: int):
        update_progress(task_id, current, total)

    out = run_pipeline(
        input_path, target_lang, output_format=fmt, progress_cb=cb
    )
    cleanup(input_path)
    return str(out)


def on_submit(file, target_lang, output_format):
    """Handle upload: validate, start task, poll until done."""
    if file is None:
        return "⚠️ Please upload a PDF or DOCX.", None

    ok, err = validate_file(file.name)
    if not ok:
        return f"⚠️ {err}", None

    ok, err = validate_language(target_lang)
    if not ok:
        return f"⚠️ {err}", None

    # Copy upload to a safe temp path we control
    from utils.file_utils import safe_temp_path
    input_path = safe_temp_path(file.name)
    Path(input_path).write_bytes(Path(file.name).read_bytes())

    task_id = create_task(meta={"target": target_lang, "fmt": output_format})
    run_in_background(task_id, _run_task, str(input_path), target_lang, output_format)

    # Poll
    last_progress = -1
    for _ in range(600):  # up to ~10 min
        t = get_task(task_id)
        if t is None:
            return "⚠️ Task vanished.", None
        if t.status == TaskStatus.DONE:
            return "✅ Translation complete. Download below.", t.result
        if t.status == TaskStatus.FAILED:
            return f"❌ Translation failed: {t.error}", None

        if t.total:
            pct = int(100 * t.progress / t.total)
            if pct != last_progress:
                last_progress = pct
                yield f"⏳ Translating… {pct}% ({t.progress}/{t.total})", None
        else:
            yield "⏳ Working…", None
        time.sleep(1)

    return "⌛ Timed out waiting for translation.", None


def build_ui() -> gr.Blocks:
    with gr.Blocks(css=CUSTOM_CSS, title=APP_NAME) as demo:
        gr.HTML(f"""
        <div class="tosh-hero">
            <h1>{APP_NAME}</h1>
            <p>{APP_TAGLINE}</p>
        </div>
        """)

        with gr.Row():
            with gr.Column(scale=1, elem_classes="tosh-card"):
                file_in = gr.File(
                    label="Upload document",
                    file_types=[".pdf", ".docx"],
                    type="filepath",
                )
                lang_in = gr.Dropdown(
                    choices=list(SUPPORTED_LANGUAGES.keys()),
                    value=DEFAULT_TARGET_LANGUAGE,
                    label="Target language",
                )
                fmt_in = gr.Radio(
                    choices=["pdf", "txt"],
                    value="pdf",
                    label="Output format",
                )
                btn = gr.Button("Translate", variant="primary")

            with gr.Column(scale=1, elem_classes="tosh-card"):
                status_out = gr.Markdown(
                    "Ready when you are. Upload a file to begin.",
                    elem_classes="tosh-status",
                )
                file_out = gr.File(label="Translated file", interactive=False)

        gr.HTML(
            f'<div class="tosh-footer">{APP_NAME} v{APP_VERSION} · '
            f'Powered by free translation backends</div>'
        )

        btn.click(
            fn=on_submit,
            inputs=[file_in, lang_in, fmt_in],
            outputs=[status_out, file_out],
        )

    return demo
