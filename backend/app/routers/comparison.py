"""
API routes for narrative generation and comparison.
"""

from fastapi import APIRouter, HTTPException

from app.models.schemas import (
    CompareRequest,
    CompareResponse,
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
