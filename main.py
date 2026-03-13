from astrbot.api import AstrBotConfig
from astrbot.api.star import Context, Star, register

from .src.application.runtime_override_service import RuntimeOverrideService
from .src.config import PluginConfig


@register(
    "runtime_overrides",
    "OpenAI Codex",
    "无需修改核心文件即可覆盖部分 AstrBot 运行时行为。",
    "0.1.1",
    "https://github.com/OpenAI",
)
class RuntimeOverridesPlugin(Star):
    def __init__(self, context: Context, config: AstrBotConfig):
        super().__init__(context)
        self.context = context
        self.config = PluginConfig.from_mapping(config or {})
        self.runtime_override_service = RuntimeOverrideService(self.config)

    async def initialize(self) -> None:
        self.runtime_override_service.apply()

    async def terminate(self) -> None:
        self.runtime_override_service.restore()
