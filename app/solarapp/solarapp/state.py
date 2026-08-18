"""Upload + prediction state. UI-independent aside from being an rx.State —
both pages can read from this, but only the predict page writes to it."""

from __future__ import annotations

import base64
import io
import json

import reflex as rx
from PIL import Image

from . import inference

UPLOAD_ID = "panel_upload"


def _pil_to_data_uri(image: Image.Image, mime: str = "image/png") -> str:
    buf = io.BytesIO()
    image.save(buf, format="PNG")
    b64 = base64.b64encode(buf.getvalue()).decode("utf-8")
    return f"data:{mime};base64,{b64}"


def _json_to_data_uri(payload: dict) -> str:
    raw = json.dumps(payload, indent=2).encode("utf-8")
    b64 = base64.b64encode(raw).decode("utf-8")
    return f"data:application/json;base64,{b64}"


class State(rx.State):
    is_loading: bool = False
    has_result: bool = False
    error: str = ""

    panel_count: int = 0
    avg_confidence: float = 0.0
    max_confidence: float = 0.0
    confidence_percents: list[int] = []

    show_original: bool = False

    original_data_uri: str = ""
    annotated_data_uri: str = ""
    coords_data_uri: str = ""

    def reset_result(self):
        self.has_result = False
        self.error = ""
        self.panel_count = 0
        self.avg_confidence = 0.0
        self.max_confidence = 0.0
        self.confidence_percents = []
        self.show_original = False
        self.original_data_uri = ""
        self.annotated_data_uri = ""
        self.coords_data_uri = ""

    def toggle_view(self):
        self.show_original = not self.show_original

    async def handle_upload(self, files: list[rx.UploadFile]):
        self.reset_result()

        if not files:
            self.error = "no file selected."
            return

        self.is_loading = True
        yield

        data = await files[0].read()

        try:
            image = Image.open(io.BytesIO(data))
            image.load()
            # normalize PNG (RGBA/palette/grayscale) and JPEG (CMYK/grayscale)
            # variants to plain RGB so the only real gate below is size, not mode
            image = image.convert("RGB")
        except Exception:
            self.error = "couldn't read that file as an image."
            self.is_loading = False
            return

        size_error = inference.check_size(image)
        if size_error:
            self.error = size_error
            self.is_loading = False
            return

        panels = inference.predict(image)
        annotated = inference.draw_panels(image, panels)

        confidences = [p["confidence"] for p in panels]

        self.panel_count = len(panels)
        self.confidence_percents = sorted((round(c * 100) for c in confidences), reverse=True)
        self.avg_confidence = round(sum(confidences) / len(confidences) * 100, 1) if confidences else 0.0
        self.max_confidence = round(max(confidences) * 100, 1) if confidences else 0.0

        self.original_data_uri = _pil_to_data_uri(image)
        self.annotated_data_uri = _pil_to_data_uri(annotated)
        self.coords_data_uri = _json_to_data_uri(
            {"panels": [{"points": p["points"], "confidence": p["confidence"]} for p in panels]}
        )
        self.has_result = True
        self.is_loading = False
