"""Page 1 — project purpose. Static content, no state."""

import reflex as rx

from .. import theme
from ..components import page_shell, stat_tile

STEPS = [
    ("01", "UPLOAD", "Drop a 400×400 aerial tile — Google or IGN imagery, PNG or JPG."),
    ("02", "SEGMENT", "YOLOv8-seg finds every individual panel instance and its confidence."),
    ("03", "EXPORT", "Get the outlined image and pixel-accurate polygon coordinates, ready to use."),
]


def step_card(number: str, title: str, body: str) -> rx.Component:
    return rx.vstack(
        rx.text(number, font_family=theme.FONT, color=theme.ACCENT_2, font_size="1.4em", font_weight="bold"),
        rx.text(title, font_family=theme.FONT, color=theme.TEXT, font_size="0.85em", letter_spacing="0.12em"),
        rx.text(body, font_family=theme.FONT, color=theme.MUTED, font_size="0.8em", line_height="1.5"),
        align="start",
        spacing="2",
        **theme.CARD_STYLE,
        padding="1.4em",
        flex="1",
        min_width="200px",
    )


def index() -> rx.Component:
    return page_shell(
        rx.vstack(
            rx.text(
                "SOLAR PANEL SEGMENTATION",
                font_family=theme.FONT,
                color=theme.MUTED,
                font_size="0.75em",
                letter_spacing="0.2em",
            ),
            rx.text(
                "PANEL_SCAN",
                font_family=theme.FONT,
                color=theme.TEXT,
                font_size="2.4em",
                font_weight="bold",
                letter_spacing="0.1em",
                text_shadow=theme.GLOW,
            ),
            rx.text(
                "Instance segmentation for rooftop and field-mounted solar panels, "
                "trained on the BDAPPV aerial dataset and served from a YOLOv8-seg model.",
                font_family=theme.FONT,
                color=theme.MUTED,
                font_size="0.9em",
                line_height="1.6",
                max_width="480px",
                text_align="center",
            ),
            spacing="3",
            align="center",
        ),
        rx.hstack(
            *[step_card(*s) for s in STEPS],
            spacing="4",
            width="100%",
            flex_wrap="wrap",
        ),
        rx.hstack(
            stat_tile("LABELED TILES", "20,988", accent=theme.ACCENT),
            stat_tile("NEGATIVE TILES", "18,307", accent=theme.ACCENT_2),
            stat_tile("MASK mAP@50", "96.2", accent=theme.ACCENT, suffix="%"),
            stat_tile("PROVIDERS", "2", accent=theme.ACCENT_2),
            spacing="4",
            width="100%",
            flex_wrap="wrap",
        ),
        rx.vstack(
            rx.text(
                "YOLOv8s-seg · BDAPPV (Google + IGN) · trained on 36,706 tiles · Reflex + PyTorch",
                font_family=theme.FONT,
                color=theme.MUTED,
                font_size="0.7em",
                letter_spacing="0.05em",
            ),
            rx.link(
                rx.box(
                    "START PREDICTING →",
                    **theme.PRIMARY_BUTTON_STYLE,
                ),
                href="/predict",
                text_decoration="none",
            ),
            spacing="4",
            align="center",
        ),
        max_width="760px",
    )
