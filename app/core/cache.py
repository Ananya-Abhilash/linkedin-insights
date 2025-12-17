import json
import redis
from app.core.config import settings

redis_client = redis.Redis(
    host=settings.REDIS_HOST,
    port=settings.REDIS_PORT,
    db=settings.REDIS_DB,
    decode_responses=True
)


def get_cache(key: str):
    value = redis_client.get(key)
    if value:
        return json.loads(value)
    return None


def set_cache(key: str, value, ttl: int | None = None):
    redis_client.setex(
        key,
        ttl or settings.CACHE_TTL_SECONDS,
        json.dumps(value)
    )


def delete_cache(key: str):
    redis_client.delete(key)
