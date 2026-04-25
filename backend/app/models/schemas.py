"""
Pydantic models for request/response schemas.
"""

from typing import Literal, Optional

from pydantic import BaseModel, Field


class BorrowerProfile(BaseModel):
    """Borrower financial profile for credit analysis."""

    name: str = Field(..., description="Borrower name")
    annual_income: float = Field(..., description="Annual income in USD")
    total_debt: float = Field(..., description="Total outstanding debt in USD")
    credit_score: int = Field(..., ge=300, le=850, description="Credit score (300-850)")
    employment_years: float = Field(..., description="Years at current employment")
    collateral_type: str = Field(..., description="Type of collateral offered")
    collateral_value: float = Field(..., description="Estimated collateral value in USD")
    loan_amount_requested: float = Field(..., description="Loan amount requested in USD")
    loan_purpose: str = Field(..., description="Purpose of the loan")
    market_conditions: str = Field(
        ..., description="Current market/economic conditions summary"
    )


class GenerateRequest(BaseModel):
    """Request to generate an AI credit narrative."""

    borrower: BorrowerProfile
    human_narrative: Optional[str] = Field(
        None, description="Optional human analyst narrative for immediate comparison"
    )


class CustomBorrowerRequest(BaseModel):
    """Request to analyze a custom borrower profile (user-submitted data)."""

    borrower: BorrowerProfile
    human_narrative: Optional[str] = Field(
        None,
        description="Optional human narrative to compare against the AI-generated one",
    )


class CompareRequest(BaseModel):
    """Request to compare AI and human narratives."""

    ai_narrative: str = Field(..., description="AI-generated credit narrative")
    human_narrative: str = Field(..., description="Human analyst credit narrative")


class ScoreBreakdown(BaseModel):
    """Detailed scoring breakdown with Phase 3 advanced metrics."""

    semantic_similarity: float = Field(
        ..., ge=0, le=1, description="SBERT semantic similarity score (0-1)"
    )
    sentiment_alignment: float = Field(
        ..., ge=0, le=1, description="Sentiment alignment score (0-1)"
    )
    section_completeness: float = Field(
        ..., ge=0, le=1, description="Section completeness score (0-1)"
    )
    overall_score: float = Field(
        ..., ge=0, le=1, description="Weighted overall score (0-1)"
    )
    bert_score_precision: float = Field(
        0.0, ge=0, le=1, description="BERTScore precision (0-1)"
    )
    bert_score_recall: float = Field(
        0.0, ge=0, le=1, description="BERTScore recall (0-1)"
    )
    bert_score_f1: float = Field(
        0.0, ge=0, le=1, description="BERTScore F1 (0-1)"
    )
    factual_accuracy: float = Field(
        0.0, ge=0, le=1, description="NER-based factual accuracy score (0-1)"
    )


class SectionScore(BaseModel):
    """Score for an individual 5 Cs section."""

    section_name: str
    ai_content: str
    human_content: str
    semantic_similarity: float
    sentiment_alignment: float
    present_in_ai: bool
    present_in_human: bool
    bert_score_precision: float = 0.0
    bert_score_recall: float = 0.0
    bert_score_f1: float = 0.0
    factual_accuracy: float = 0.0


class CompareResponse(BaseModel):
    """Response from narrative comparison."""

    ai_narrative: str
    human_narrative: str
    scores: ScoreBreakdown
    section_scores: list[SectionScore]


class GenerateResponse(BaseModel):
    """Response from narrative generation."""

    ai_narrative: str
    borrower_profile: BorrowerProfile
    comparison: Optional[CompareResponse] = None


class SampleProfile(BaseModel):
    """A sample borrower profile with pre-written human narrative."""

    id: str
    borrower: BorrowerProfile
    human_narrative: str
    description: str
    profile_type: Literal["professional", "lay_person"] = "professional"
