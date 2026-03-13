# astrbot_plugin_runtime_overrides

<div align="center">

<a href="./README.md">English</a> |
<a href="./README_zh.md">简体中文</a>

</div>

一个用于覆盖部分 AstrBot 运行时行为的插件，无需直接修改 AstrBot 核心文件。

## 功能说明

- 支持按日志级别覆盖 WebUI 控制台颜色。
- 插件卸载时会恢复 WebUI 控制台原始颜色。
- 不影响终端中的日志颜色显示。
- 应用配置前会校验颜色值，避免无效配置污染运行时行为。

## 项目结构

- `main.py`：插件入口与生命周期钩子
- `src/config.py`：配置解析与标准化
- `src/application/`：运行时覆盖编排逻辑
- `src/infrastructure/`：AstrBot 相关覆盖适配层
- `src/utils/`：可复用工具函数

## 配置说明

在 AstrBot 插件配置页面中编辑：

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

规则：

- 支持 `#RGB` 和 `#RRGGBB`
- 留空时保留该级别的 AstrBot 默认颜色
- 非法颜色值会被忽略，并记录警告日志
- 仅影响 WebUI 控制台，不影响终端输出

## 版本更新说明

### v0.1.1

- 新增独立的中英文 README，并支持点击切换语言。
- 新增功能说明与版本更新说明。
- 优化插件元数据文案。

### v0.1.0

- 初始版本发布。
- 增加按日志级别覆盖 WebUI 控制台颜色的能力。
- 增加插件卸载时自动恢复原始颜色的能力。
