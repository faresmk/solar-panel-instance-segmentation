"""Page 2 — upload, run the model, inspect + download results."""

import reflex as rx

from .. import theme
from ..components import page_shell, stat_tile
from ..state import UPLOAD_ID, State


def upload_zone() -> rx.Component:
    return rx.vstack(
        rx.upload(
            rx.vstack(
                rx.text(
                    "DROP 400×400 IMAGE",
                    font_family=theme.FONT,
                    color=theme.ACCENT,
                    font_size="0.95em",
                    letter_spacing="0.12em",
                ),
                rx.text(
                    "or click to browse — .png / .jpg, any color mode",
                    font_family=theme.FONT,
                    color=theme.MUTED,
                    font_size="0.75em",
                ),
                align="center",
                spacing="1",
                padding_y="2.5em",
            ),
            id=UPLOAD_ID,
            accept={"image/png": [".png"], "image/jpeg": [".jpg", ".jpeg"]},
            max_files=1,
            multiple=False,
            border=f"1.5px dashed {theme.ACCENT}66",
            border_radius="10px",
            background=theme.PANEL_BG,
            width="100%",
            _hover={"border_color": theme.ACCENT, "box_shadow": theme.GLOW},
            transition="all 0.15s ease",
        ),
        rx.hstack(
            rx.foreach(
                rx.selected_files(UPLOAD_ID),
                lambda f: rx.text(f, font_family=theme.FONT, color=theme.MUTED, font_size="0.75em"),
            ),
            spacing="2",
        ),
        rx.button(
            rx.cond(
                State.is_loading,
                rx.hstack(rx.spinner(size="1"), rx.text("SCANNING...")),
                rx.text("ANALYZE"),
            ),
            on_click=State.handle_upload(rx.upload_files(upload_id=UPLOAD_ID)),
            loading=State.is_loading,
            disabled=State.is_loading,
            **theme.PRIMARY_BUTTON_STYLE,
        ),
        spacing="4",
        width="100%",
    )


def error_banner() -> rx.Component:
    return rx.cond(
        State.error != "",
        rx.box(
            rx.text(f"⚠ {State.error}", font_family=theme.FONT, color=theme.ERROR, font_size="0.85em"),
            border=f"1px solid {theme.ERROR}55",
            background=f"{theme.ERROR}11",
            border_radius="6px",
            padding="0.75em 1em",
            width="100%",
        ),
    )


def download_button(label: str, data_uri: rx.Var, filename: str) -> rx.Component:
    return rx.button(
        label,
        on_click=rx.download(data=data_uri, filename=filename),
        **theme.SECONDARY_BUTTON_STYLE,
    )


def confidence_badges() -> rx.Component:
    return rx.vstack(
        rx.text(
            "PER-PANEL CONFIDENCE",
            font_family=theme.FONT,
            color=theme.MUTED,
            font_size="0.7em",
            letter_spacing="0.1em",
        ),
        rx.hstack(
            rx.foreach(
                State.confidence_percents,
                lambda p: rx.box(
                    f"{p}%",
                    font_family=theme.FONT,
                    font_size="0.75em",
                    color=theme.ACCENT_2,
                    border=f"1px solid {theme.ACCENT_2}55",
                    border_radius="4px",
                    padding="0.25em 0.6em",
                ),
            ),
            spacing="2",
            flex_wrap="wrap",
        ),
        align="start",
        spacing="2",
        width="100%",
    )


def result_section() -> rx.Component:
    return rx.cond(
        State.has_result,
        rx.vstack(
            rx.hstack(
                stat_tile("PANELS", State.panel_count, accent=theme.ACCENT),
                stat_tile("AVG CONFIDENCE", State.avg_confidence, accent=theme.ACCENT_2, suffix="%"),
                stat_tile("MAX CONFIDENCE", State.max_confidence, accent=theme.ACCENT, suffix="%"),
                spacing="3",
                width="100%",
            ),
            confidence_badges(),
            rx.box(
                rx.hstack(
                    rx.text(
                        rx.cond(State.show_original, "ORIGINAL", "ANNOTATED"),
                        font_family=theme.FONT,
                        color=theme.MUTED,
                        font_size="0.7em",
                        letter_spacing="0.1em",
                    ),
                    rx.spacer(),
                    rx.button(
                        rx.cond(State.show_original, "SHOW ANNOTATED", "SHOW ORIGINAL"),
                        on_click=State.toggle_view,
                        **theme.SECONDARY_BUTTON_STYLE,
                        size="1",
                    ),
                    width="100%",
                    align="center",
                ),
                rx.image(
                    src=rx.cond(State.show_original, State.original_data_uri, State.annotated_data_uri),
                    width="100%",
                    border_radius="8px",
                    border=f"1px solid {theme.BORDER}",
                    margin_top="0.6em",
                ),
                width="100%",
            ),
            rx.hstack(
                download_button("↓ ANNOTATED PNG", State.annotated_data_uri, "panels_annotated.png"),
                download_button("↓ COORDINATES JSON", State.coords_data_uri, "panels_coordinates.json"),
                spacing="3",
            ),
            spacing="4",
            width="100%",
        ),
    )


def index() -> rx.Component:
    return page_shell(
        rx.vstack(
            rx.text(
                "PREDICT",
                font_family=theme.FONT,
                color=theme.TEXT,
                font_size="1.6em",
                font_weight="bold",
                letter_spacing="0.15em",
                text_shadow=theme.GLOW,
            ),
            rx.text(
                "upload a 400×400 tile to run the model",
                font_family=theme.FONT,
                color=theme.MUTED,
                font_size="0.8em",
                letter_spacing="0.08em",
            ),
            spacing="1",
            align="center",
        ),
        rx.vstack(
            upload_zone(),
            error_banner(),
            result_section(),
            spacing="6",
            width="100%",
            padding="2.5em",
            **theme.CARD_STYLE,
            box_shadow="0 0 40px #00000088",
        ),
        max_width="620px",
    )
