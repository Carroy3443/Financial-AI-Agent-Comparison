"""
Narrative comparison and scoring service.
Computes semantic similarity, sentiment alignment, and section completeness.
"""

import re

from app.models.schemas import CompareResponse, ScoreBreakdown, SectionScore

# The 5 Cs sections to look for in narratives
FIVE_CS_SECTIONS = [
    "Character", "Capacity", "Capital", "Collateral", "Conditions",
]


async def compare_narratives(
    ai_narrative: str, human_narrative: str,
) -> CompareResponse:
    """Compare AI and human narratives and compute scoring metrics."""
    ai_sections = _parse_sections(ai_narrative)
    human_sections = _parse_sections(human_narrative)

    section_scores = []
    for section_name in FIVE_CS_SECTIONS:
        ai_content = ai_sections.get(section_name, "")
        human_content = human_sections.get(section_name, "")

        similarity = _compute_text_similarity(ai_content, human_content)
        sentiment = _compute_sentiment_alignment(
            ai_content, human_content,
        )

        section_scores.append(
            SectionScore(
                section_name=section_name,
                ai_content=ai_content,
                human_content=human_content,
                semantic_similarity=similarity,
                sentiment_alignment=sentiment,
                present_in_ai=bool(ai_content.strip()),
                present_in_human=bool(human_content.strip()),
            )
        )

    valid_similarities = [
        s.semantic_similarity
        for s in section_scores
        if s.present_in_ai and s.present_in_human
    ]
    valid_sentiments = [
        s.sentiment_alignment
        for s in section_scores
        if s.present_in_ai and s.present_in_human
    ]

    avg_similarity = (
        sum(valid_similarities) / len(valid_similarities)
        if valid_similarities else 0.0
    )
    avg_sentiment = (
        sum(valid_sentiments) / len(valid_sentiments)
        if valid_sentiments else 0.0
    )

    human_sections_present = sum(
        1 for s in section_scores if s.present_in_human
    )
    both_present = sum(
        1 for s in section_scores
        if s.present_in_ai and s.present_in_human
    )
    completeness = (
        both_present / human_sections_present
        if human_sections_present > 0 else 0.0
    )

    overall = (
        0.5 * avg_similarity
        + 0.3 * avg_sentiment
        + 0.2 * completeness
    )

    scores = ScoreBreakdown(
        semantic_similarity=round(avg_similarity, 4),
        sentiment_alignment=round(avg_sentiment, 4),
        section_completeness=round(completeness, 4),
        overall_score=round(overall, 4),
    )

    return CompareResponse(
        ai_narrative=ai_narrative,
        human_narrative=human_narrative,
        scores=scores,
        section_scores=section_scores,
    )


def _parse_sections(narrative: str) -> dict[str, str]:
    """Parse a narrative into 5 Cs sections."""
    sections: dict[str, str] = {}
    current_section = None
    current_content: list[str] = []

    for line in narrative.split("\n"):
        stripped = line.strip().strip("*").strip("#").strip()
        matched_section = None
        for section_name in FIVE_CS_SECTIONS:
            if stripped.lower().startswith(section_name.lower()):
                matched_section = section_name
                break

        if matched_section:
            if current_section:
                sections[current_section] = "\n".join(
                    current_content
                ).strip()
            current_section = matched_section
            current_content = []
            remainder = (
                stripped[len(matched_section):]
                .strip().lstrip(":").lstrip("-").strip()
            )
            if remainder:
                current_content.append(remainder)
        elif current_section:
            current_content.append(line)

    if current_section:
        sections[current_section] = "\n".join(
            current_content
        ).strip()

    return sections


def _compute_text_similarity(text_a: str, text_b: str) -> float:
    """
    Compute semantic similarity between two texts.
    Uses word overlap; will upgrade to sentence-transformers.
    """
    if not text_a.strip() or not text_b.strip():
        return 0.0

    words_a = set(re.findall(r'\w+', text_a.lower()))
    words_b = set(re.findall(r'\w+', text_b.lower()))

    if not words_a or not words_b:
        return 0.0

    intersection = words_a & words_b
    union = words_a | words_b

    return len(intersection) / len(union) if union else 0.0


def _compute_sentiment_alignment(
    text_a: str, text_b: str,
) -> float:
    """
    Compute sentiment alignment between two texts.
    Uses keyword-based sentiment; will upgrade to NLP.
    """
    if not text_a.strip() or not text_b.strip():
        return 0.0

    positive_words = {
        "strong", "excellent", "good", "healthy", "stable",
        "consistent", "reliable", "adequate", "favorable",
        "positive", "manageable", "acceptable", "solid",
        "demonstrates", "supports",
    }
    negative_words = {
        "weak", "poor", "limited", "constrained", "elevated",
        "challenging", "risk", "concern", "below", "delinquent",
        "insufficient", "volatile", "declining", "uncertain",
        "adverse",
    }

    def _sentiment_score(text: str) -> float:
        words = set(re.findall(r'\w+', text.lower()))
        pos_count = len(words & positive_words)
        neg_count = len(words & negative_words)
        total = pos_count + neg_count
        if total == 0:
            return 0.5
        return pos_count / total

    score_a = _sentiment_score(text_a)
    score_b = _sentiment_score(text_b)

    return 1.0 - abs(score_a - score_b)
