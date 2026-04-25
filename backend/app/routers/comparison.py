"""
API routes for narrative generation and comparison.
"""

import os

from fastapi import APIRouter, HTTPException

from app.models.schemas import (
    CompareRequest,
    CompareResponse,
    CustomBorrowerRequest,
    GenerateRequest,
    GenerateResponse,
)
from app.services.generator import generate_narrative
from app.services.scorer import compare_narratives

router = APIRouter()


@router.post("/generate", response_model=GenerateResponse)
async def generate(request: GenerateRequest):
    """Generate an AI credit narrative from borrower data."""
    try:
        ai_narrative = await generate_narrative(request.borrower)
        response = GenerateResponse(
            ai_narrative=ai_narrative,
            borrower_profile=request.borrower,
        )
        if request.human_narrative:
            comparison = await compare_narratives(
                ai_narrative, request.human_narrative
            )
            response.comparison = comparison
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/compare", response_model=CompareResponse)
async def compare(request: CompareRequest):
    """Compare AI and human narratives and return scoring."""
    try:
        result = await compare_narratives(
            request.ai_narrative, request.human_narrative
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/analyze-custom", response_model=GenerateResponse)
async def analyze_custom_borrower(request: CustomBorrowerRequest):
    """
    Accept custom borrower data, generate an AI narrative, and
    optionally compare it against a provided human narrative.
    This endpoint allows users to input their own borrower profiles
    rather than using pre-built samples.
    """
    try:
        ai_narrative = await generate_narrative(request.borrower)
        response = GenerateResponse(
            ai_narrative=ai_narrative,
            borrower_profile=request.borrower,
        )
        if request.human_narrative:
            comparison = await compare_narratives(
                ai_narrative, request.human_narrative
            )
            response.comparison = comparison
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/mode")
async def get_mode():
    """Return the current generation mode (live or mock)."""
    has_key = bool(os.getenv("OPENAI_API_KEY"))
    return {
        "mode": "live" if has_key else "mock",
        "ai_model": "gpt-4o-mini" if has_key else "template-generator",
        "scoring": "sbert-bertscore-ner-vader",
    }
