"""Event Dispatcher for Desktop Agent with WebSocket streaming and HTTP fallback."""

import json
import hashlib
import asyncio
import logging
import httpx
import websockets
from typing import Dict, Set, Optional
from .models import EventPayload
from .config import Config

logger = logging.getLogger(__name__)


class EventDispatcher:
    """Dispatches event payloads to the Notification Server over WebSockets with HTTP failover."""

    def __init__(self, config: Config):
        self.config = config
        self.sent_event_hashes: Dict[str, float] = {}  # hash -> timestamp for TTL pruning
        self.ttl_seconds = 60.0  # deduplication window
        self.queue: asyncio.Queue[EventPayload] = asyncio.Queue()
        self.client = httpx.AsyncClient(timeout=10.0)
        self.ws: Optional[websockets.WebSocketClientProtocol] = None
        self.is_running = True

    def _compute_hash(self, event: EventPayload) -> str:
        data_str = f"{event.agent}:{event.event_type}:{event.title}:{event.message}"
        return hashlib.sha256(data_str.encode("utf-8")).hexdigest()

    def _prune_expired_hashes(self, now: float):
        expired = [h for h, ts in self.sent_event_hashes.items() if now - ts > self.ttl_seconds]
        for h in expired:
            del self.sent_event_hashes[h]

    async def dispatch(self, event: EventPayload) -> bool:
        now = asyncio.get_event_loop().time()
        self._prune_expired_hashes(now)

        event_hash = self._compute_hash(event)
        if event_hash in self.sent_event_hashes:
            logger.debug(f"Skipping duplicate event within window: {event.event_id}")
            return False

        self.sent_event_hashes[event_hash] = now
        await self.queue.put(event)
        return True

    async def start_worker(self):
        """Background worker consuming queue and delivering events."""
        while self.is_running:
            try:
                event = await asyncio.wait_for(self.queue.get(), timeout=1.0)
                success = await self._send_event(event)
                self.queue.task_done()
                if not success:
                    logger.error(f"Failed to dispatch event after retries: {event.event_id}")
            except asyncio.TimeoutError:
                continue

    async def _send_event(self, event: EventPayload) -> bool:
        url = f"{self.config.server.url}/api/v1/events"
        headers = {
            "Authorization": f"Bearer {self.config.server.secret_key}",
            "Content-Type": "application/json"
        }

        for attempt in range(self.config.server.max_retries):
            try:
                response = await self.client.post(url, json=event.model_dump(), headers=headers)
                if response.status_code in (200, 201, 202):
                    logger.info(f"Dispatched event: {event.event_id} ({event.event_type})")
                    return True
            except Exception as e:
                logger.warning(f"Dispatch attempt {attempt + 1} failed: {e}")
            await asyncio.sleep(self.config.server.retry_interval)
        return False

    async def close(self):
        self.is_running = False
        await self.client.aclose()
