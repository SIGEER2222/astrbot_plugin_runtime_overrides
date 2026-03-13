from __future__ import annotations

from dataclasses import dataclass
from typing import Any

SUPPORTED_LEVELS = ("DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL")


@dataclass(frozen=True)
class WebUIConsoleColorConfig:
    level_colors: dict[str, str]

    @classmethod
    def from_mapping(cls, raw_config: Any) -> "WebUIConsoleColorConfig":
        if not isinstance(raw_config, dict):
            return cls(level_colors={})

        parsed: dict[str, str] = {}
        for key, value in raw_config.items():
            level = str(key).upper()
            if level not in SUPPORTED_LEVELS:
                continue
            if isinstance(value, str) and value.strip():
                parsed[level] = value.strip()
        return cls(level_colors=parsed)


@dataclass(frozen=True)
class PluginConfig:
    enabled: bool
    webui_console_colors: WebUIConsoleColorConfig

    @classmethod
    def from_mapping(cls, raw_config: Any) -> "PluginConfig":
        if not isinstance(raw_config, dict):
            raw_config = {}

        return cls(
            enabled=bool(raw_config.get("enabled", True)),
            webui_console_colors=WebUIConsoleColorConfig.from_mapping(
                raw_config.get("webui_console_colors", {})
            ),
        )
