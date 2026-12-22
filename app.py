"""Tosh Translator — application entry point."""
import gradio as gr

from config import HOST, PORT, APP_NAME
from ui.gradio_app import build_ui
from ui.components import CUSTOM_CSS
from utils.logger import get_logger

log = get_logger("app")

if __name__ == "__main__":
    log.info("Starting %s on %s:%s", APP_NAME, HOST, PORT)
    demo = build_ui()
    demo.launch(
        server_name=HOST,
        server_port=PORT,
        show_error=True,
        theme=gr.themes.Base(primary_hue="blue", secondary_hue="orange"),
        css=CUSTOM_CSS,
    )