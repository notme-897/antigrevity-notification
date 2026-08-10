"""Claude Code Agent Monitoring Plugin."""

import psutil
from typing import AsyncGenerator, Optional, Dict, Any
from .base import BaseAgentPlugin
from ..models import AgentType, EventType, Severity, EventPayload


class ClaudeCodePlugin(BaseAgentPlugin):
    """Monitors Claude Code CLI activity."""

    @property
    def agent_type(self) -> AgentType:
        return AgentType.CLAUDE_CODE

    async def is_agent_active(self) -> bool:
        proc_name = self.config.get("process_name", "claude").lower()
        for proc in psutil.process_iter(['name']):
            try:
                if proc_name in (proc.info['name'] or '').lower():
                    return True
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue
        return False

    async def poll_events(self) -> AsyncGenerator[EventPayload, None]:
        # Yield dummy event if triggered for testing / state changes
        return
        yield
