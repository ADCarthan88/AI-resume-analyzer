from fastapi import Request, HTTPException
from starlette.middleware.base import BaseHTTPMiddleware
import time

class SecurityMiddleware(BaseHTTPMiddleware):
    def __init__(self, app):
        super().__init__(app)
        self.rate_limit = {}
    
    async def dispatch(self, request: Request, call_next):
        client_ip = request.client.host if request.client else "unknown"
        current_time = time.time()
        
        # Rate limiting - allow 10 requests per second per IP
        if client_ip in self.rate_limit:
            if current_time - self.rate_limit[client_ip] < 0.1:  # 100ms between requests
                raise HTTPException(status_code=429, detail="Rate limit exceeded")
        
        self.rate_limit[client_ip] = current_time
        
        # Clean old entries
        if len(self.rate_limit) > 1000:
            cutoff = current_time - 60
            self.rate_limit = {ip: timestamp for ip, timestamp in self.rate_limit.items() if timestamp > cutoff}
        
        # Security headers
        response = await call_next(request)
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["X-XSS-Protection"] = "1; mode=block"
        
        return response