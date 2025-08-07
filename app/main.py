from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from sqladmin import Admin
from sqlalchemy import text
from app.config import settings
from app.database import engine
from app.admin.views import (
    UserAdmin, UserProfileAdmin, PropertyAdmin, RoomAdmin,
    TopicAdmin, JobAdmin, PreventiveMaintenanceAdmin, MachineAdmin
)
import os
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create FastAPI app
app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create uploads directory if not exists
os.makedirs(settings.UPLOAD_DIR, exist_ok=True)

# Mount static files
app.mount("/uploads", StaticFiles(directory=settings.UPLOAD_DIR), name="uploads")

# Create SQLAdmin instance
admin = Admin(
    app, 
    engine, 
    title="Maintenance Admin",
    base_url="/admin",
    logo_url="https://example.com/logo.png"
)

# Register admin views
admin.add_view(UserAdmin)
admin.add_view(UserProfileAdmin)
admin.add_view(PropertyAdmin)
admin.add_view(RoomAdmin)
admin.add_view(TopicAdmin)
admin.add_view(JobAdmin)
admin.add_view(PreventiveMaintenanceAdmin)
admin.add_view(MachineAdmin)

@app.get("/")
async def root():
    return {
        "message": "Maintenance Management System API",
        "version": settings.VERSION,
        "admin": "/admin",
        "docs": "/docs",
        "redoc": "/redoc"
    }

@app.on_event("startup")
async def startup_event():
    """Startup event handler"""
    logger.info("Starting up Maintenance Management System...")
    
    # Check database connection
    try:
        with engine.connect() as conn:
            result = conn.execute(text("SELECT 1"))
            result.fetchone()
        logger.info("Database connection successful")
    except Exception as e:
        logger.error(f"Database connection failed: {e}")
        # Don't raise the exception, just log it for now
        logger.warning("Continuing without database connection")

@app.on_event("shutdown")
async def shutdown_event():
    """Shutdown event handler"""
    logger.info("Shutting down...")

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    try:
        # Check database
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        
        return {
            "status": "healthy",
            "database": "connected",
            "version": settings.VERSION
        }
    except Exception as e:
        return {
            "status": "unhealthy",
            "database": "disconnected",
            "error": str(e)
        }

@app.get("/api/v1/info")
async def api_info():
    """API information endpoint"""
    return {
        "name": settings.PROJECT_NAME,
        "version": settings.VERSION,
        "description": "Maintenance Management System API"
    }