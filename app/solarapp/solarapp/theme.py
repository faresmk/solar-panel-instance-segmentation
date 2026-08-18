"""Shared "electric robot terminal" theme constants — colors, font, glows.
Both pages import from here so the look stays one system, not two."""

BG = "#05060a"
PANEL_BG = "#0b0d12"
CARD_BG = "#0e1117"
BORDER = "#1c232b"

ACCENT = "#2bffd6"  # cyan — primary action / headline numbers
ACCENT_2 = "#9b6bff"  # purple — secondary action / identity

TEXT = "#d8fdf6"
MUTED = "#5c6b73"
ERROR = "#ff4d6d"

FONT = "'JetBrains Mono', 'Fira Code', ui-monospace, SFMono-Regular, Menlo, monospace"

GLOW = f"0 0 12px {ACCENT}55, 0 0 2px {ACCENT}aa"
GLOW_2 = f"0 0 12px {ACCENT_2}55, 0 0 2px {ACCENT_2}aa"

CARD_STYLE = {
    "background": PANEL_BG,
    "border": f"1px solid {BORDER}",
    "border_radius": "14px",
}

PRIMARY_BUTTON_STYLE = {
    "font_family": FONT,
    "letter_spacing": "0.1em",
    "background": BG,
    "color": ACCENT,
    "border": f"1px solid {ACCENT}",
    "border_radius": "6px",
    "padding": "0.6em 1.6em",
    "_hover": {"box_shadow": GLOW, "background": f"{ACCENT}11"},
    "cursor": "pointer",
}

SECONDARY_BUTTON_STYLE = {
    "font_family": FONT,
    "font_size": "0.8em",
    "letter_spacing": "0.08em",
    "background": "transparent",
    "color": ACCENT_2,
    "border": f"1px solid {ACCENT_2}",
    "border_radius": "6px",
    "padding": "0.5em 1.1em",
    "_hover": {"box_shadow": f"0 0 10px {ACCENT_2}66", "background": f"{ACCENT_2}11"},
    "cursor": "pointer",
}
