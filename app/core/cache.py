import json
import redis
from app.core.config import settings

# Create Redis client
redis_client = redis.Redis(
    host=settings.REDIS_HOST,
    port=settings.REDIS_PORT,
    db=settings.REDIS_DB,
    decode_responses=True
)


def get_cache(key: str):
    """
    Get cached value by key
    """
    value = redis_client.get(key)
    if value:
        return json.loads(value)
    return None


def set_cache(key: str, value, ttl: int | None = None):
    """
    Set cache with TTL
    """
    redis_client.setex(
        key,
        ttl or settings.CACHE_TTL_SECONDS,
        json.dumps(value)
    )


def delete_cache(key: str):
    """
    Delete cache key
    """
    redis_client.delete(key)
