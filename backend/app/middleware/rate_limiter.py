import time
from fastapi import HTTPException, Request
from starlette.middleware.base import BaseHTTPMiddleware
import redis
from app.core.config import settings

class RateLimiter(BaseHTTPMiddleware):
    def __init__(self, app, requests_per_minute: int = 60):
        super().__init__(app)
        self.requests_per_minute = requests_per_minute
        self.redis_client = redis.from_url(settings.REDIS_URL)
    
    async def dispatch(self, request: Request, call_next):
        client_ip = request.client.host
        key = f"rate_limit:{client_ip}"
        
        current_requests = self.redis_client.get(key)
        if current_requests is None:
            self.redis_client.setex(key, 60, 1)
        elif int(current_requests) >= self.requests_per_minute:
            raise HTTPException(status_code=429, detail="Rate limit exceeded")
        else:
            self.redis_client.incr(key)
        
        return await call_next(request)
