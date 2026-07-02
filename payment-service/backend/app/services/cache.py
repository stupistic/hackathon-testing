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
