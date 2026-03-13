from __future__ import annotations

from dataclasses import dataclass
from typing import Any

SUPPORTED_LEVELS = ("DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL")


def _normalize_string_list(raw_value: Any) -> tuple[str, ...]:
    if isinstance(raw_value, str):
        candidates = raw_value.replace(",", "\n").splitlines()
    elif isinstance(raw_value, list | tuple | set):
        candidates = raw_value
    else:
        return ()

    normalized: list[str] = []
    seen: set[str] = set()
    for item in candidates:
        value = str(item).strip()
        if not value or value in seen:
            continue
        seen.add(value)
        normalized.append(value)
    return tuple(normalized)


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
    disabled_proactive_text_reply_groups: tuple[str, ...]

    @classmethod
    def from_mapping(cls, raw_config: Any) -> "PluginConfig":
        if not isinstance(raw_config, dict):
            raw_config = {}

        return cls(
            enabled=bool(raw_config.get("enabled", True)),
            webui_console_colors=WebUIConsoleColorConfig.from_mapping(
                raw_config.get("webui_console_colors", {})
            ),
            disabled_proactive_text_reply_groups=_normalize_string_list(
                raw_config.get(
                    "disabled_proactive_text_reply_groups",
                    raw_config.get("disabled_active_reply_groups", []),
                )
            ),
        )
