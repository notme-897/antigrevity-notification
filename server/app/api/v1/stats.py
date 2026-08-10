from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from ...database import get_db
from ...schemas import StatsResponse
from ...services.stats_service import calculate_stats

router = APIRouter()


@router.get("/", response_model=StatsResponse)
async def get_system_stats(db: AsyncSession = Depends(get_db)):
    return await calculate_stats(db)
