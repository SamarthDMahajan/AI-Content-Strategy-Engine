from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from typing import List, Optional, Dict, Any
import os
import json
from datetime import datetime, timedelta

# Import routers
from app.routers import trends, content, strategy, competitors, auth

# Create FastAPI app
app = FastAPI(
    title="ContentAI API",
    description="API for AI-powered content strategy platform",
    version="1.0.0"
)

# Configure CORS
origins = [
    "http://localhost:3000",  # React frontend
    "http://localhost:8000",  # FastAPI docs
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(trends.router, prefix="/api/trends", tags=["Trend Discovery"])
app.include_router(content.router, prefix="/api/content", tags=["Content Analysis"])
app.include_router(strategy.router, prefix="/api/strategy", tags=["Strategy Generator"])
app.include_router(competitors.router, prefix="/api/competitors", tags=["Competitor Tracking"])

@app.get("/", tags=["Root"])
async def root():
    """
    Root endpoint that returns API information
    """
    return {
        "message": "Welcome to ContentAI API",
        "version": "1.0.0",
        "docs": "/docs",
        "redoc": "/redoc"
    }

@app.get("/api/health", tags=["Health"])
async def health_check():
    """
    Health check endpoint
    """
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "version": "1.0.0"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
