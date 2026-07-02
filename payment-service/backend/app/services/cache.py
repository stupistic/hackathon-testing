import os
import logging
import redis as redis_lib

logger = logging.getLogger(__name__)

REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379")

_client = None


def get_redis():
    global _client
    try:
        if _client is None:
            _client = redis_lib.from_url(
                REDIS_URL,
                decode_responses=True,
                socket_connect_timeout=2,
                socket_timeout=2,
            )
        _client.ping()
        return _client
    except Exception as e:
        logger.warning(f"Redis unavailable: {e}")
        _client = None
        return None


def check_redis_connection() -> str:
    return "connected" if get_redis() is not None else "disconnected"


def cache_forever(key: str, value: str) -> bool:
    """Cache a value with no expiry - useful for rarely-changing reference
    data (e.g. category lists). Caller is responsible for invalidating via
    clear_cache() when the underlying data changes."""
    redis = get_redis()
    if redis is None:
        return False
    try:
        redis.set(key, value)
        return True
    except Exception as e:
        logger.warning(f"Redis write error: {e}")
        return False


def clear_cache(key: str) -> bool:
    redis = get_redis()
    if redis is None:
        return False
    try:
        redis.delete(key)
        return True
    except Exception as e:
        logger.warning(f"Redis delete error: {e}")
        return False
