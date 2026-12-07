import uuid
import time
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from app.core.logger import setup_logger

logger = setup_logger("SessionMiddleware")

class SessionTrackingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        session_id = request.headers.get("X-Session-ID", str(uuid.uuid4()))
        start_time = time.time()
        
        logger.info(f"Incoming Request | Session: {session_id} | Path: {request.url.path}")
        
        # Attach session to request state
        request.state.session_id = session_id
        
        response = await call_next(request)
        
        process_time = time.time() - start_time
        response.headers["X-Session-ID"] = session_id
        response.headers["X-Process-Time"] = str(round(process_time, 4))
        
        logger.info(f"Completed Request | Session: {session_id} | Status: {response.status_code} | Time: {process_time:.4f}s")
        return response