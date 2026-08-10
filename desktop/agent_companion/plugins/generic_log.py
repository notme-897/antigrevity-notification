"""Generic Log File Agent Monitoring Plugin."""

import re
from pathlib import Path
from typing import AsyncGenerator, Optional, Dict, Any
from .base import BaseAgentPlugin
from ..models import AgentType, EventType, Severity, EventPayload


class GenericLogPlugin(BaseAgentPlugin):
    """Monitors any custom log file using regex patterns to detect agent state changes."""

    def __init__(self, config: Optional[Dict[str, Any]] = None):
        super().__init__(config)
        self.file_path = Path(self.config.get("file_path", "agent.log"))
        self.last_position = 0

    @property
    def agent_type(self) -> AgentType:
        return AgentType.GENERIC

    async def is_agent_active(self) -> bool:
        return self.file_path.exists()

    async def poll_events(self) -> AsyncGenerator[EventPayload, None]:
        if not self.file_path.exists():
            return

        try:
            with open(self.file_path, "r", encoding="utf-8") as f:
                f.seek(self.last_position)
                lines = f.readlines()
                self.last_position = f.tell()

                for line in lines:
                    if "WAITING_FOR_INPUT" in line or "PERMISSION_REQUIRED" in line:
                        yield EventPayload(
                            agent=AgentType.GENERIC,
                            event_type=EventType.WAITING_FOR_INPUT,
                            title="Agent Requires Attention",
                            message=line.strip(),
                            severity=Severity.CRITICAL
                        )
                    elif "TASK_COMPLETED" in line:
                        yield EventPayload(
                            agent=AgentType.GENERIC,
                            event_type=EventType.TASK_COMPLETED,
                            title="Task Completed",
                            message=line.strip(),
                            severity=Severity.INFO
                        )
        except Exception:
            pass
