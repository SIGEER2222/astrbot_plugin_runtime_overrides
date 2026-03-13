# astrbot_plugin_runtime_overrides

<div align="center">

<a href="./README.md">English</a> |
<a href="./README_zh.md">简体中文</a>

</div>

An AstrBot plugin for overriding selected runtime behavior without editing AstrBot core files.

## Feature Overview

- Override WebUI console colors by log level.
- Restore the original WebUI console colors when the plugin is unloaded.
- Keep terminal log colors unchanged.
- Validate color values before applying them to avoid invalid runtime overrides.

## Project Layout

- `main.py`: plugin entrypoint and lifecycle hooks
- `src/config.py`: configuration parsing and normalization
- `src/application/`: runtime override orchestration
- `src/infrastructure/`: AstrBot-specific override adapters
- `src/utils/`: reusable helpers

## Configuration

Open the plugin configuration page in AstrBot and edit:

```json
{
  "enabled": true,
  "webui_console_colors": {
    "DEBUG": "#93C5FD",
    "INFO": "#86EFAC",
    "WARNING": "#FCD34D",
    "ERROR": "#FCA5A5",
    "CRITICAL": "#EF4444"
  }
}
```

Rules:

- Supports `#RGB` and `#RRGGBB`
- Empty values keep the default AstrBot color for that level
- Invalid values are ignored and logged as warnings
- This only affects the WebUI console

## Version Notes

### v0.1.1

- Added separate English and Chinese README files with clickable language switching.
- Added feature overview and version notes.
- Improved plugin metadata text.

### v0.1.0

- Initial release.
- Added WebUI console color override support by log level.
- Added automatic restore on plugin unload.
