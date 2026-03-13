from __future__ import annotations

from collections.abc import Awaitable, Callable
from typing import Any

from astrbot.api import logger


class ActiveReplyGroupOverrider:
    def __init__(self, disabled_group_ids: tuple[str, ...]) -> None:
        self.disabled_group_ids = set(disabled_group_ids)
        self._original_need_active_reply: (
            Callable[[Any, Any], Awaitable[bool]] | None
        ) = None

    def apply(self) -> None:
        if not self.disabled_group_ids:
            return

        from astrbot.builtin_stars.astrbot.long_term_memory import LongTermMemory

        if self._original_need_active_reply is not None:
            return

        original_need_active_reply = LongTermMemory.need_active_reply
        self._original_need_active_reply = original_need_active_reply
        disabled_group_ids = self.disabled_group_ids

        async def overridden_need_active_reply(ltm: Any, event: Any) -> bool:
            group_id = event.get_group_id()
            if group_id is not None and str(group_id).strip() in disabled_group_ids:
                return False
            return await original_need_active_reply(ltm, event)

        LongTermMemory.need_active_reply = overridden_need_active_reply
        logger.info(
            f"Applied active reply group override for {len(disabled_group_ids)} group(s)."
        )

    def restore(self) -> None:
        if self._original_need_active_reply is None:
            return

        from astrbot.builtin_stars.astrbot.long_term_memory import LongTermMemory

        LongTermMemory.need_active_reply = self._original_need_active_reply
        self._original_need_active_reply = None
