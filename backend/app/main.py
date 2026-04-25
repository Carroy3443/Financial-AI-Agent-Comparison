"""
Financial AI Agent Comparison - Backend API
FastAPI application for credit narrative generation and comparison scoring.
Phase 3: SBERT + BERTScore + spaCy NER scoring pipeline.
"""

import os
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.data.sample_profiles import SAMPLE_PROFILES
from app.routers import comparison, samples


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan handler."""
    yield


app = FastAPI(
    title="Financial AI Agent Comparison API",
    description="API for comparing AI-generated credit narratives against human analyst narratives",
    version="0.3.0",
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
    professional = sum(1 for p in SAMPLE_PROFILES if p.profile_type == "professional")
    lay_person = sum(1 for p in SAMPLE_PROFILES if p.profile_type == "lay_person")
    return {
        "status": "healthy",
        "version": "0.3.0",
        "mode": "live" if has_api_key else "mock",
        "ai_provider": "OpenAI GPT-4o-mini" if has_api_key else "Template Generator",
        "scoring_engine": "SBERT + BERTScore + spaCy-NER + VADER",
        "sample_profiles": len(SAMPLE_PROFILES),
        "profile_breakdown": {
            "professional": professional,
            "lay_person": lay_person,
        },
    }


# Serve frontend static files (for production deployment)
STATIC_DIR = Path(__file__).resolve().parent.parent / "static"
if STATIC_DIR.is_dir():
    app.mount("/assets", StaticFiles(directory=STATIC_DIR / "assets"), name="static-assets")

    @app.get("/{full_path:path}")
    async def serve_spa(request: Request, full_path: str):
        """Serve the SPA index.html for all non-API routes."""
        file_path = (STATIC_DIR / full_path).resolve()
        if file_path.is_file() and file_path.is_relative_to(STATIC_DIR.resolve()):
            return FileResponse(file_path)
        return FileResponse(STATIC_DIR / "index.html")
