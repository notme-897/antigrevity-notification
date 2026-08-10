import logging
import httpx
from ..config import settings
from ..schemas import EventCreate

logger = logging.getLogger(__name__)


async def send_ntfy_notification(event: EventCreate) -> bool:
    """Dispatches a push notification to ntfy.sh gateway."""
    url = f"{settings.NTFY_SERVER_URL}/{settings.NTFY_TOPIC}"
    headers = {
        "Title": event.title,
        "Priority": "5" if event.severity == "critical" else "3",
        "Tags": "warning,robot" if event.severity == "critical" else "information"
    }

    try:
        async with httpx.AsyncClient(timeout=5.0) as client:
            resp = await client.post(url, data=event.message, headers=headers)
            return resp.status_code == 200
    except Exception as e:
        logger.warning(f"Failed to dispatch to ntfy.sh: {e}")
        return False
