from __future__ import annotations

from astrbot.api import logger

from ..config import PluginConfig
from ..infrastructure.webui_console_color_overrider import WebUIConsoleColorOverrider


class RuntimeOverrideService:
    def __init__(self, config: PluginConfig) -> None:
        self.config = config
        self.webui_console_color_overrider = WebUIConsoleColorOverrider(
            self.config.webui_console_colors.level_colors
        )

    def apply(self) -> None:
        if not self.config.enabled:
            logger.info("RuntimeOverrides is disabled. Skipping runtime overrides.")
            return

        self.webui_console_color_overrider.apply()

    def restore(self) -> None:
        self.webui_console_color_overrider.restore()
