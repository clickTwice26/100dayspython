import os
import redis
import json
from dotenv import load_dotenv

load_dotenv()

REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379")

# Create a Redis connection pool
redis_client = redis.from_url(REDIS_URL, decode_responses=True)

# 24 hours in seconds
CACHE_TTL = 86400

def get_cached_guideline(user_id: str) -> str | None:
    """
    Retrieve a cached guideline for the user if it exists.
    """
    key = f"guideline:{user_id}"
    try:
        cached_data = redis_client.get(key)
        return cached_data
    except Exception as e:
        print(f"Redis cache read error: {e}")
        return None

def set_cached_guideline(user_id: str, guideline: str):
    """
    Save the newly generated guideline in Redis with a 24-hour expiration.
    """
    key = f"guideline:{user_id}"
    try:
        redis_client.setex(key, CACHE_TTL, guideline)
    except Exception as e:
        print(f"Redis cache write error: {e}")
