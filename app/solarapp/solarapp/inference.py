"""Model loading + prediction, kept separate from the UI (solarapp.py) so
big-image support (SAHI tiling) can slot in here later without touching any
Reflex code."""

from __future__ import annotations

import io
from pathlib import Path
from typing import TypedDict

import torch
from PIL import Image, ImageDraw
from ultralytics import YOLO

# app/solarapp/solarapp/inference.py -> 4 levels up is the project root
# ("advanced ML"), where 02_train.ipynb exports app_model/best.pt.
MODEL_PATH = Path(__file__).resolve().parent.parent.parent.parent / "app_model" / "best.pt"

# same device selection as 02_train.ipynb, so the app matches training exactly
if torch.cuda.is_available():
    DEVICE = "cuda"
elif hasattr(torch.backends, "mps") and torch.backends.mps.is_available():
    DEVICE = "mps"
else:
    DEVICE = "cpu"

REQUIRED_SIZE = (400, 400)
IMGSZ = 416  # must match training imgsz in 02_train.ipynb — changes detection confidences/counts
CONF = 0.25
IOU = 0.5

OUTLINE_COLOR = (34, 255, 214)  # electric cyan, matches the UI accent
OUTLINE_WIDTH = 3


class Panel(TypedDict):
    points: list[list[float]]
    confidence: float


_model: YOLO | None = None


def load_model() -> YOLO:
    """Load the model once (call at app startup, not per upload)."""
    global _model
    if _model is None:
        if not MODEL_PATH.exists():
            raise FileNotFoundError(f"model not found at {MODEL_PATH}")
        _model = YOLO(str(MODEL_PATH))
    return _model


def check_size(image: Image.Image) -> str | None:
    """Return an error message if the image isn't exactly 400x400, else None."""
    if image.size != REQUIRED_SIZE:
        w, h = image.size
        return f"image is {w}x{h} — this model only accepts {REQUIRED_SIZE[0]}x{REQUIRED_SIZE[1]} tiles."
    return None


def predict(image: Image.Image) -> list[Panel]:
    """Run the model on a single 400x400 tile. A tile this size is one shot
    for the model, no tiling/SAHI needed."""
    model = load_model()
    result = model.predict(image, device=DEVICE, imgsz=IMGSZ, conf=CONF, iou=IOU, verbose=False)[0]

    polys = result.masks.xy if result.masks is not None else []
    confs = result.boxes.conf.tolist() if result.boxes is not None else []

    return [
        {"points": poly.tolist(), "confidence": round(float(conf), 4)}
        for poly, conf in zip(polys, confs)
    ]


def draw_panels(image: Image.Image, panels: list[Panel]) -> Image.Image:
    """Return a copy of image with each panel's outline drawn on it."""
    annotated = image.convert("RGB").copy()
    draw = ImageDraw.Draw(annotated)
    for panel in panels:
        points = [tuple(p) for p in panel["points"]]
        if len(points) >= 2:
            draw.polygon(points, outline=OUTLINE_COLOR, width=OUTLINE_WIDTH)
    return annotated


def to_png_bytes(image: Image.Image) -> bytes:
    buf = io.BytesIO()
    image.save(buf, format="PNG")
    return buf.getvalue()
