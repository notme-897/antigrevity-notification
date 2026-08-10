from typing import Any, Dict, Optional, List
from pydantic import BaseModel


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    client_id: Optional[str] = None


class EventCreate(BaseModel):
    event_id: str
    agent: str
    event_type: str
    title: str
    message: str
    severity: str = "warning"
    timestamp: str
    metadata: Dict[str, Any] = {}


class EventResponse(EventCreate):
    status: str = "pending"

    class Config:
        from_attributes = True


class ActionRequest(BaseModel):
    action: str  # continue, dismiss, snooze
    snooze_minutes: Optional[int] = 2


class StatsResponse(BaseModel):
    total_tasks: int
    total_interruptions: int
    avg_duration_seconds: float
    avg_response_time_seconds: float
    desktop_online: bool
