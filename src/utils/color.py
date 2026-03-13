from __future__ import annotations

import re

HEX_COLOR_PATTERN = re.compile(r"^#?(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})$")

SUPPORTED_WEBUI_ANSI_COLORS = {
    "\u001b[1;34m": (57, 197, 187),
    "\u001b[1;36m": (0, 255, 255),
    "\u001b[1;33m": (255, 255, 0),
    "\u001b[31m": (255, 0, 0),
    "\u001b[1;31m": (255, 0, 0),
    "\u001b[32m": (0, 255, 0),
}


class InvalidHexColorError(ValueError):
    """Raised when a configured color is not a valid hex color."""


def normalize_hex_color(value: str) -> str:
    color = value.strip()
    if not HEX_COLOR_PATTERN.fullmatch(color):
        raise InvalidHexColorError(f"invalid hex color: {value}")
    if not color.startswith("#"):
        color = f"#{color}"
    if len(color) == 4:
        color = "#" + "".join(char * 2 for char in color[1:])
    return color.upper()


def hex_to_ansi_color(color: str) -> str:
    normalized = normalize_hex_color(color)
    red = int(normalized[1:3], 16)
    green = int(normalized[3:5], 16)
    blue = int(normalized[5:7], 16)
    return min(
        SUPPORTED_WEBUI_ANSI_COLORS.items(),
        key=lambda item: (
            (item[1][0] - red) ** 2
            + (item[1][1] - green) ** 2
            + (item[1][2] - blue) ** 2
        ),
    )[0]
