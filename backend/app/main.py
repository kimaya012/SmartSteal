from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlalchemy import text

from app.core.config import settings
from app.core.database import engine
from app.core.redis import check_redis, close_redis


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Startup and shutdown events.
    """
    yield

    # Close Redis connection gracefully
    await close_redis()

    # Dispose database connection pool
    await engine.dispose()


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    lifespan=lifespan,
)


@app.get("/")
async def root():
    return {
        "message": f"Welcome to {settings.APP_NAME}"
    }


@app.get("/health")
async def health():
    """
    Health check for database and Redis.
    """

    db_status = "disconnected"
    redis_status = "disconnected"

    # Database check
    try:
        async with engine.connect() as conn:
            await conn.execute(text("SELECT 1"))
        db_status = "connected"
    except Exception:
        pass

    # Redis check
    if await check_redis():
        redis_status = "connected"

    overall = (
        "healthy"
        if db_status == "connected" and redis_status == "connected"
        else "degraded"
    )

    return {
        "status": overall,
        "database": db_status,
        "redis": redis_status,
    }