"""Abstract base class for all AI agent monitoring plugins."""

from abc import ABC, abstractmethod
from typing import AsyncGenerator, Optional, Dict, Any
from ..models import AgentType, EventPayload


class BaseAgentPlugin(ABC):
    """Extensible plugin interface adhering to Open/Closed Principle."""

    def __init__(self, config: Optional[Dict[str, Any]] = None):
        self.config = config or {}
        self.is_running = False

    @property
    @abstractmethod
    def agent_type(self) -> AgentType:
        """Returns the identifier of the agent."""
        pass

    @abstractmethod
    async def is_agent_active(self) -> bool:
        """Checks if the agent process or service is currently running on the desktop."""
        pass

    @abstractmethod
    async def poll_events(self) -> AsyncGenerator[EventPayload, None]:
        """Asynchronously monitors agent activities and yields EventPayloads."""
        pass

    async def start(self):
        self.is_running = True

    async def stop(self):
        self.is_running = False
