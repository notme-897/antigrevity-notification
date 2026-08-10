from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from ...database import get_db
from ...schemas import EventCreate, EventResponse, ActionRequest
from ...services.event_service import event_service
from ...models import EventRecord

router = APIRouter()


@router.post("/", response_model=EventResponse)
async def post_event(event: EventCreate, db: AsyncSession = Depends(get_db)):
    record = await event_service.process_event(db, event)
    return record


@router.get("/", response_model=List[EventResponse])
async def list_events(limit: int = 50, db: AsyncSession = Depends(get_db)):
    records = await event_service.get_events(db, limit)
    return records


@router.post("/{event_id}/action")
async def handle_event_action(event_id: str, action_req: ActionRequest, db: AsyncSession = Depends(get_db)):
    record = await db.get(EventRecord, event_id)
    if not record:
        raise HTTPException(status_code=404, detail="Event not found")

    record.status = action_req.action
    await db.commit()
    return {"status": "acknowledged", "event_id": event_id, "action": action_req.action}
