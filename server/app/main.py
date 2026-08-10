from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .config import settings
from .database import init_db
from .api.v1.auth import router as auth_router
from .api.v1.events import router as events_router
from .api.v1.stats import router as stats_router
from .api.v1.ws import router as ws_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield


app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router, prefix=f"{settings.API_V1_STR}/auth", tags=["auth"])
app.include_router(events_router, prefix=f"{settings.API_V1_STR}/events", tags=["events"])
app.include_router(stats_router, prefix=f"{settings.API_V1_STR}/stats", tags=["stats"])
app.include_router(ws_router, prefix=settings.API_V1_STR, tags=["websocket"])


@app.get("/")
async def root():
    return {"message": "Agent Companion Notification Backend Active", "version": settings.VERSION}
