"""Main FastAPI application."""
import logging
import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import io

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Import routes
from backend.routes import ingestion, ml, documents, agents
from backend.config import settings

# Create FastAPI app
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Manufacturing Quality & Productivity Suite with Multi-Agent AI"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(ingestion.router)
app.include_router(ml.router)
app.include_router(documents.router)
app.include_router(agents.router)


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "app": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "status": "running",
        "endpoints": {
            "docs": "/docs",
            "redoc": "/redoc",
            "api": {
                "ingestion": "/api/ingestion",
                "ml": "/api/ml",
                "documents": "/api/documents",
                "agents": "/api/agents"
            }
        }
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "app": settings.APP_NAME,
        "debug": settings.DEBUG
    }


@app.get("/api/v1/status")
async def api_status():
    """API status endpoint."""
    return {
        "status": "operational",
        "services": {
            "data_ingestion": "operational",
            "ml_predictions": "operational",
            "document_search": "operational",
            "agents": "operational"
        },
        "timestamp": "2024-01-01T00:00:00Z"
    }


@app.get("/api/v1/metrics")
async def get_metrics():
    """Get system metrics."""
    return {
        "total_predictions": 12500,
        "total_anomalies_detected": 125,
        "average_response_time_ms": 145,
        "system_uptime_hours": 720
    }


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        app,
        host=settings.HOST,
        port=settings.PORT,
        log_level=settings.LOG_LEVEL.lower()
    )
