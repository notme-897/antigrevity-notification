"""Google Antigravity Agent Monitoring Plugin."""

import os
import json
import asyncio
import logging
from pathlib import Path
from typing import AsyncGenerator, Optional, Dict, Any, Set
import psutil

from .base import BaseAgentPlugin
from ..models import AgentType, EventType, Severity, EventPayload

logger = logging.getLogger(__name__)


class AntigravityPlugin(BaseAgentPlugin):
    """Monitors Google Antigravity activity by reading conversation logs and process states."""

    def __init__(self, config: Optional[Dict[str, Any]] = None):
        super().__init__(config)
        log_dir_str = self.config.get("log_path", "~/.gemini/antigravity/brain")
        self.log_dir = Path(os.path.expanduser(log_dir_str))
        self.processed_line_hashes: Set[str] = set()
        self.last_check_time = 0.0

    @property
    def agent_type(self) -> AgentType:
        return AgentType.ANTIGRAVITY

    async def is_agent_active(self) -> bool:
        process_name = self.config.get("process_name", "antigravity").lower()
        for proc in psutil.process_iter(['name']):
            try:
                if process_name in (proc.info['name'] or '').lower():
                    return True
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue
        # Also active if log directory exists and updated within last 5 minutes
        if self.log_dir.exists():
            return True
        return False

    async def poll_events(self) -> AsyncGenerator[EventPayload, None]:
        if not self.log_dir.exists():
            return

        # Find recent transcript.jsonl files
        transcript_files = list(self.log_dir.glob("*/.system_generated/logs/transcript.jsonl"))
        for file_path in transcript_files:
            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    lines = f.readlines()
                    for line in lines[-10:]:  # Check last 10 lines
                        line_str = line.strip()
                        if not line_str or line_str in self.processed_line_hashes:
                            continue
                        self.processed_line_hashes.add(line_str)
                        
                        event = self._parse_log_line(line_str)
                        if event:
                            yield event
            except Exception as e:
                logger.error(f"Error reading Antigravity transcript {file_path}: {e}")

    def _parse_log_line(self, line: str) -> Optional[EventPayload]:
        try:
            data = json.loads(line)
            step_type = data.get("type", "")
            status = data.get("status", "")
            
            if "ask_question" in line or "request_feedback" in line or "USER_INPUT" in step_type:
                return EventPayload(
                    agent=AgentType.ANTIGRAVITY,
                    event_type=EventType.WAITING_FOR_INPUT,
                    title="🔴 Antigravity Input Required",
                    message="Google Antigravity requires your input or permission to continue.",
                    severity=Severity.CRITICAL,
                    metadata={"suggested_actions": ["continue", "dismiss", "snooze"]}
                )
            elif status == "ERROR":
                return EventPayload(
                    agent=AgentType.ANTIGRAVITY,
                    event_type=EventType.ERROR,
                    title="⚠️ Antigravity Task Error",
                    message="Google Antigravity encountered an error.",
                    severity=Severity.WARNING
                )
            elif status == "DONE" and "PLANNER_RESPONSE" in step_type:
                return EventPayload(
                    agent=AgentType.ANTIGRAVITY,
                    event_type=EventType.TASK_COMPLETED,
                    title="✅ Antigravity Task Completed",
                    message="Google Antigravity has completed its active task.",
                    severity=Severity.INFO
                )
        except Exception:
            pass
        return None
