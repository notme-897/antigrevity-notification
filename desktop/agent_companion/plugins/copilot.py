"""GitHub Copilot Monitoring Plugin."""

import psutil
from typing import AsyncGenerator
from .base import BaseAgentPlugin
from ..models import AgentType, EventPayload


class GitHubCopilotPlugin(BaseAgentPlugin):
    @property
    def agent_type(self) -> AgentType:
        return AgentType.GITHUB_COPILOT

    async def is_agent_active(self) -> bool:
        proc_name = self.config.get("process_name", "copilot").lower()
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
