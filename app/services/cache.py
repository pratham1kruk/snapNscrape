# app/services/cache.py
"""
Cache service using Redis for storing/retrieving OCR results.
Falls back to in-memory dict if Redis is unavailable.
"""

import redis
import json
import time
from typing import Optional, Dict

class Cache:
    def __init__(self, redis_url: str = "redis://redis:6379/0"):
        try:
            self.r = redis.from_url(redis_url, decode_responses=True)
            self.r.ping()
            self.use_redis = True
        except Exception:
            self.r = {}
            self.use_redis = False

    def set(self, key: str, value: Dict, ttl: int = 3600):
        if self.use_redis:
            self.r.setex(key, ttl, json.dumps(value))
        else:
            self.r[key] = (value, time.time() + ttl)

    def get(self, key: str) -> Optional[Dict]:
        if self.use_redis:
            data = self.r.get(key)
            return json.loads(data) if data else None
        else:
            if key in self.r:
                value, expiry = self.r[key]
                if time.time() < expiry:
                    return value
                else:
                    del self.r[key]
            return None

cache = Cache()
