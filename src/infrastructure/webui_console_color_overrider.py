from __future__ import annotations

import copy

from astrbot.api import logger
from astrbot.core.log import _QueueAnsiColorFilter

from ..utils.color import InvalidHexColorError, hex_to_ansi_color, normalize_hex_color


class WebUIConsoleColorOverrider:
    def __init__(self, configured_colors: dict[str, str]) -> None:
        self.configured_colors = configured_colors
        self._original_level_colors: dict[str, str] | None = None

    def apply(self) -> None:
        if self._original_level_colors is None:
            self._original_level_colors = copy.deepcopy(
                _QueueAnsiColorFilter._LEVEL_COLOR
            )

        patched_colors = copy.deepcopy(_QueueAnsiColorFilter._LEVEL_COLOR)
        applied_levels: list[str] = []

        for level, raw_color in self.configured_colors.items():
            try:
                patched_colors[level] = hex_to_ansi_color(raw_color)
                applied_levels.append(f"{level}={normalize_hex_color(raw_color)}")
            except InvalidHexColorError:
                logger.warning(
                    "RuntimeOverrides ignored invalid WebUI color for %s: %s",
                    level,
                    raw_color,
                )

        _QueueAnsiColorFilter._LEVEL_COLOR.clear()
        _QueueAnsiColorFilter._LEVEL_COLOR.update(patched_colors)

        if applied_levels:
            logger.info(
                "RuntimeOverrides applied WebUI console colors: %s",
                ", ".join(applied_levels),
            )
        else:
            logger.info("RuntimeOverrides loaded without custom WebUI console colors.")

    def restore(self) -> None:
        if self._original_level_colors is None:
            return

        _QueueAnsiColorFilter._LEVEL_COLOR.clear()
        _QueueAnsiColorFilter._LEVEL_COLOR.update(self._original_level_colors)
        logger.info("RuntimeOverrides restored the original WebUI console colors.")
