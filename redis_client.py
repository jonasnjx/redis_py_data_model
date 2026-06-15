"""
connection details come from environment variables loaded from a .env file,
"""

import os

from dotenv import load_dotenv
import redis

load_dotenv()


def get_redis() -> redis.Redis:
    """
    return a redis client connected using the .env settings.

    decode_responses=true makes redis return strings instead of raw bytes,
    e.g. "100" instead of b"100".
    """
    client = redis.Redis(
        host=os.getenv("REDIS_HOST", "localhost"),
        port=int(os.getenv("REDIS_PORT", "6379")),
        password=os.getenv("REDIS_PASSWORD") or None,
        decode_responses=True,
    )
    # fail fast with a clear error if the database is unreachable
    client.ping()
    return client
