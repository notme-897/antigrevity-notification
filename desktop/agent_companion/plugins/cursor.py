"""Cursor IDE Agent Monitoring Plugin."""

import psutil
from typing import AsyncGenerator, Optional, Dict, Any
from .base import BaseAgentPlugin
from ..models import AgentType, EventType, Severity, EventPayload


class CursorPlugin(BaseAgentPlugin):
    """Monitors Cursor AI editor state and notifications."""

    @property
    def agent_type(self) -> AgentType:
        return AgentType.CURSOR

    async def is_agent_active(self) -> bool:
        proc_name = self.config.get("process_name", "cursor").lower()
        for proc in psutil.process_iter(['name']):
            try:
                if proc_name in (proc.info['name'] or '').lower():
                    return True
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue
        return False

    async def poll_events(self) -> AsyncGenerator[EventPayload, None]:
        return
        yield
