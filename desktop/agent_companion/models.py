"""Data models and protocol definitions for Agent Companion."""

from datetime import datetime, timezone
from enum import Enum
import uuid
from typing import Any, Dict, Optional
from pydantic import BaseModel, Field


class AgentType(str, Enum):
    ANTIGRAVITY = "Antigravity"
    CLAUDE_CODE = "ClaudeCode"
    CURSOR = "Cursor"
    OPENAI_CODEX = "OpenAICodex"
    GEMINI_CLI = "GeminiCLI"
    GITHUB_COPILOT = "GitHubCopilot"
    WINDSURF = "Windsurf"
    CONTINUE_DEV = "ContinueDev"
    AIDER = "Aider"
    ANYTHING_LLM = "AnythingLLM"
    GENERIC = "Generic"


class EventType(str, Enum):
    TASK_COMPLETED = "task_completed"
    WAITING_FOR_INPUT = "waiting_for_input"
    PERMISSION_REQUIRED = "permission_required"
    ERROR = "error"
    IDLE_STATE = "idle_state"


class Severity(str, Enum):
    INFO = "info"
    WARNING = "warning"
    CRITICAL = "critical"


class EventPayload(BaseModel):
    event_id: str = Field(default_factory=lambda: f"evt_{uuid.uuid4().hex[:12]}")
    agent: AgentType
    event_type: EventType
    title: str
    message: str
    severity: Severity = Severity.WARNING
    timestamp: str = Field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    metadata: Dict[str, Any] = Field(default_factory=dict)
