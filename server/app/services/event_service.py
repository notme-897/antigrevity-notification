import time
import hashlib
import logging
from typing import Dict, List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from ..models import EventRecord
from ..schemas import EventCreate
from ..transports.websocket import manager as ws_manager
from ..transports.ntfy import send_ntfy_notification

logger = logging.getLogger(__name__)


class EventService:
    def __init__(self):
        self.seen_hashes: Dict[str, float] = {}  # hash -> timestamp
        self.ttl_seconds = 60.0

    def _hash_event(self, event: EventCreate) -> str:
        data = f"{event.agent}:{event.event_type}:{event.title}:{event.message}"
        return hashlib.sha256(data.encode("utf-8")).hexdigest()

    def _prune_expired_hashes(self, now: float):
        expired = [h for h, ts in self.seen_hashes.items() if now - ts > self.ttl_seconds]
        for h in expired:
            del self.seen_hashes[h]

    async def process_event(self, db: AsyncSession, event: EventCreate) -> EventRecord:
        now = time.time()
        self._prune_expired_hashes(now)

        event_hash = self._hash_event(event)
        if event_hash in self.seen_hashes:
            logger.info(f"Deduplicated server event within TTL window: {event.event_id}")
            existing = await db.get(EventRecord, event.event_id)
            if existing:
                return existing

        self.seen_hashes[event_hash] = now

        record = EventRecord(
            id=event.event_id,
            agent=event.agent,
            event_type=event.event_type,
            title=event.title,
            message=event.message,
            severity=event.severity,
            timestamp=event.timestamp,
            metadata_json=event.metadata,
            status="pending"
        )
        db.add(record)
        await db.commit()
        await db.refresh(record)

        # Broadcast real-time over WebSockets
        await ws_manager.broadcast(event.model_dump())

        # Forward to ntfy push gateway
        await send_ntfy_notification(event)

        return record

    async def get_events(self, db: AsyncSession, limit: int = 50) -> List[EventRecord]:
        result = await db.execute(select(EventRecord).order_by(EventRecord.created_at.desc()).limit(limit))
        return list(result.scalars().all())


event_service = EventService()
