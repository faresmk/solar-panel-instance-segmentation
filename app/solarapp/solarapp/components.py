"""Shared chrome: the top nav and small building blocks both pages reuse."""

import reflex as rx

from . import theme


def navbar() -> rx.Component:
    return rx.hstack(
        rx.link(
            rx.hstack(
                rx.text("◎", color=theme.ACCENT, font_size="1.1em", text_shadow=theme.GLOW),
                rx.text(
                    "PANEL_SCAN",
                    font_family=theme.FONT,
                    color=theme.TEXT,
                    font_weight="bold",
                    letter_spacing="0.15em",
                    font_size="0.95em",
                ),
                spacing="2",
                align="center",
            ),
            href="/",
            text_decoration="none",
        ),
        rx.spacer(),
        rx.hstack(
            rx.link(
                "PROJECT",
                href="/",
                font_family=theme.FONT,
                font_size="0.8em",
                letter_spacing="0.1em",
                color=theme.MUTED,
                text_decoration="none",
                _hover={"color": theme.ACCENT},
            ),
            rx.link(
                "PREDICT",
                href="/predict",
                font_family=theme.FONT,
                font_size="0.8em",
                letter_spacing="0.1em",
                color=theme.MUTED,
                text_decoration="none",
                _hover={"color": theme.ACCENT},
            ),
            spacing="6",
        ),
        width="100%",
        padding="1.2em 2em",
        background=theme.PANEL_BG,
        border_bottom=f"1px solid {theme.BORDER}",
        position="sticky",
        top="0",
        z_index="10",
    )


def page_shell(*children, max_width: str = "560px") -> rx.Component:
    return rx.box(
        navbar(),
        rx.center(
            rx.vstack(*children, spacing="6", width="100%", max_width=max_width, padding="3em 2em"),
            width="100%",
        ),
        width="100%",
        min_height="100vh",
        background=theme.BG,
    )


def stat_tile(label: str, value, accent: str = theme.ACCENT, suffix: str = "") -> rx.Component:
    """A single-number stat tile — label in muted ink, value carries the accent."""
    return rx.vstack(
        rx.text(
            label,
            font_family=theme.FONT,
            color=theme.MUTED,
            font_size="0.7em",
            letter_spacing="0.1em",
        ),
        rx.hstack(
            rx.text(
                value,
                font_family=theme.FONT,
                color=accent,
                font_size="1.6em",
                font_weight="bold",
                text_shadow=f"0 0 12px {accent}55, 0 0 2px {accent}aa",
            ),
            rx.text(suffix, font_family=theme.FONT, color=accent, font_size="0.9em") if suffix else rx.fragment(),
            align="baseline",
            spacing="1",
        ),
        spacing="1",
        align="start",
        **theme.CARD_STYLE,
        padding="1em 1.4em",
        flex="1",
    )
