"""
API routes for sample borrower profiles.
"""

from fastapi import APIRouter, HTTPException

from app.data.sample_profiles import SAMPLE_PROFILES
from app.models.schemas import SampleProfile

router = APIRouter()


@router.get("/samples", response_model=list[SampleProfile])
async def list_samples():
    """Get all sample borrower profiles."""
    return SAMPLE_PROFILES


@router.get("/samples/{sample_id}", response_model=SampleProfile)
async def get_sample(sample_id: str):
    """Get a specific sample borrower profile."""
    for profile in SAMPLE_PROFILES:
        if profile.id == sample_id:
            return profile
    raise HTTPException(status_code=404, detail="Sample profile not found")
