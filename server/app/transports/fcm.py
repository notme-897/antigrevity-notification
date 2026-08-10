"""Firebase Cloud Messaging (FCM) Push Transport Adapter."""

import logging
import httpx
from ..config import settings
from ..schemas import EventCreate

logger = logging.getLogger(__name__)


async def send_fcm_notification(event: EventCreate, device_token: str) -> bool:
    """Dispatches push notification via FCM REST API."""
    if not settings.SECRET_KEY or device_token == "":
        return False

    url = "https://fcm.googleapis.com/fcm/send"
    headers = {
        "Authorization": f"key={settings.SECRET_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "to": device_token,
        "priority": "high" if event.severity == "critical" else "normal",
        "notification": {
            "title": event.title,
            "body": event.message,
            "sound": "default"
        },
        "data": {
            "event_id": event.event_id,
            "agent": event.agent,
            "severity": event.severity
        }
    }

    try:
        async with httpx.AsyncClient(timeout=5.0) as client:
            resp = await client.post(url, json=payload, headers=headers)
            return resp.status_code == 200
    except Exception as e:
        logger.warning(f"Failed to dispatch FCM push notification: {e}")
        return False
