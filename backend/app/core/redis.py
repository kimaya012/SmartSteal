from redis.asyncio import Redis
from redis.exceptions import RedisError

from app.core.config import settings

# Global Redis client
redis_client = Redis.from_url(
    settings.REDIS_URL,
    encoding="utf-8",
    decode_responses=True,
)


async def get_redis() -> Redis:
    """
    Return the shared Redis client.
    """
    return redis_client


async def check_redis() -> bool:
    """
    Returns True if Redis is reachable.
    """
    try:
        await redis_client.ping()
        return True
    except RedisError:
        return False


async def close_redis() -> None:
    """
    Close the Redis connection pool.
    """
    await redis_client.aclose()