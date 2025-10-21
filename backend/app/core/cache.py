import redis
import json
import hashlib
from typing import Optional, Any
from app.core.config import settings

class CacheManager:
    def __init__(self):
        self.redis_client = redis.from_url(settings.REDIS_URL)
    
    def _generate_key(self, prefix: str, data: str) -> str:
        hash_obj = hashlib.md5(data.encode())
        return f"{prefix}:{hash_obj.hexdigest()}"
    
    async def get_analysis(self, resume_text: str) -> Optional[dict]:
        key = self._generate_key("analysis", resume_text)
        cached = self.redis_client.get(key)
        return json.loads(cached) if cached else None
    
    async def set_analysis(self, resume_text: str, analysis: dict, ttl: int = 3600):
        key = self._generate_key("analysis", resume_text)
        self.redis_client.setex(key, ttl, json.dumps(analysis))

cache = CacheManager()
