from app.core.cache import get_cache, set_cache, delete_cache


def get_or_set_cache(key: str, fetch_func, ttl: int | None = None):
    cached_data = get_cache(key)
    if cached_data is not None:
        return cached_data

    data = fetch_func()
    if data is not None:
        set_cache(key, data, ttl)

    return data


def invalidate_cache(keys: list[str]):
    for key in keys:
        delete_cache(key)
