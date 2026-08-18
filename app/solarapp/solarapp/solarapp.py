"""App entrypoint: loads the model once at process startup and registers
both pages. All UI logic lives in pages/, state in state.py, model logic in
inference.py — kept apart so each can change independently."""

import reflex as rx

from . import inference, theme
from .pages import home, predict

inference.load_model()

app = rx.App(
    style={
        "font_family": theme.FONT,
        "background": theme.BG,
    },
)
app.add_page(home.index, route="/", title="PANEL_SCAN — Project")
app.add_page(predict.index, route="/predict", title="PANEL_SCAN — Predict")
