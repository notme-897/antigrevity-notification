from datetime import datetime, timezone
from sqlalchemy import Column, String, DateTime, Text, JSON, Integer
from .database import Base


class EventRecord(Base):
    __tablename__ = "events"

    id = Column(String, primary_key=True, index=True)
    agent = Column(String, index=True, nullable=False)
    event_type = Column(String, index=True, nullable=False)
    title = Column(String, nullable=False)
    message = Column(Text, nullable=False)
    severity = Column(String, nullable=False, default="warning")
    timestamp = Column(String, nullable=False)
    metadata_json = Column(JSON, nullable=True)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    status = Column(String, default="pending")  # pending, acknowledged, dismissed
