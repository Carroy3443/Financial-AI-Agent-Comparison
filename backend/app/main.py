"""
Financial AI Agent Comparison - Backend API
FastAPI application for credit narrative generation and comparison scoring.
"""

import os
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.data.sample_profiles import SAMPLE_PROFILES
from app.routers import comparison, samples


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan handler."""
    yield


app = FastAPI(
    title="Financial AI Agent Comparison API",
    description="API for comparing AI-generated credit narratives against human analyst narratives",
    version="0.2.0",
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
    """Health check endpoint with mode and capability info."""
    has_api_key = bool(os.getenv("OPENAI_API_KEY"))
    return {
        "status": "healthy",
        "version": "0.2.0",
        "mode": "live" if has_api_key else "mock",
        "ai_provider": "OpenAI GPT-4o-mini" if has_api_key else "Template Generator",
        "scoring_engine": "TF-IDF + VADER",
        "sample_profiles": len(SAMPLE_PROFILES),
    }
