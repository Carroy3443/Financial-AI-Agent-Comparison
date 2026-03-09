"""
Financial AI Agent Comparison - Backend API
FastAPI application for credit narrative generation and comparison scoring.
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import comparison, samples


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan handler."""
    yield


app = FastAPI(
    title="Financial AI Agent Comparison API",
    description="API for comparing AI-generated credit narratives against human analyst narratives",
    version="0.1.0",
    lifespan=lifespan,
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(comparison.router, prefix="/api", tags=["comparison"])
app.include_router(samples.router, prefix="/api", tags=["samples"])


@app.get("/api/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "version": "0.1.0"}
