from fastapi import FastAPI
from app.middleware.session_middleware import SessionTrackingMiddleware
from app.controllers.dairy_controller import router as dairy_router
from app.core.logger import setup_logger

logger = setup_logger("MainApp")

app = FastAPI(
    title="AI-Based Integrated Dairy Health Intelligence System",
    version="2.0",
    description="Production-grade backend with Adapter Pattern, Session Management, and Logging."
)

# Register Session & Logging Middleware
app.add_middleware(SessionTrackingMiddleware)

# Register Controllers / Routers
app.include_router(dairy_router)

@app.get("/")
def read_root():
    logger.info("Root health check endpoint accessed.")
    return {
        "status": "online",
        "system": "Dairy Health Intelligence Gateway",
        "architecture": "Clean MVC with Adapter Pattern"
    }