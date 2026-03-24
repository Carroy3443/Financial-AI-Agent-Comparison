"""
Narrative comparison and scoring service.
Computes semantic similarity via TF-IDF cosine similarity,
sentiment alignment via NLTK VADER, and section completeness.
"""

import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from app.models.schemas import CompareResponse, ScoreBreakdown, SectionScore

# Ensure NLTK data is available
try:
    nltk.data.find("sentiment/vader_lexicon.zip")
except LookupError:
    nltk.download("vader_lexicon", quiet=True)

# Initialize VADER sentiment analyzer (singleton)
_vader = SentimentIntensityAnalyzer()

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

        similarity = _compute_semantic_similarity(ai_content, human_content)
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


def _compute_semantic_similarity(text_a: str, text_b: str) -> float:
    """
    Compute semantic similarity between two texts using TF-IDF
    cosine similarity. Uses unigrams and bigrams with English
    stop word removal for meaningful term comparison.
    """
    if not text_a.strip() or not text_b.strip():
        return 0.0

    try:
        vectorizer = TfidfVectorizer(
            stop_words="english",
            ngram_range=(1, 2),
            max_features=5000,
        )
        tfidf_matrix = vectorizer.fit_transform([text_a, text_b])
        sim = cosine_similarity(
            tfidf_matrix[0:1], tfidf_matrix[1:2],
        )
        return float(sim[0][0])
    except ValueError:
        return 0.0


def _compute_sentiment_alignment(
    text_a: str, text_b: str,
) -> float:
    """
    Compute sentiment alignment between two texts using NLTK VADER
    sentiment analysis. Compares both compound polarity and the
    positive/negative/neutral distribution between the two texts.
    Returns a score from 0 to 1.
    """
    if not text_a.strip() or not text_b.strip():
        return 0.0

    scores_a = _vader.polarity_scores(text_a)
    scores_b = _vader.polarity_scores(text_b)

    # Compare compound scores (range -1 to 1)
    compound_diff = abs(scores_a["compound"] - scores_b["compound"])
    compound_alignment = 1.0 - (compound_diff / 2.0)

    # Compare positive/negative/neutral distribution
    pos_diff = abs(scores_a["pos"] - scores_b["pos"])
    neg_diff = abs(scores_a["neg"] - scores_b["neg"])
    neu_diff = abs(scores_a["neu"] - scores_b["neu"])
    distribution_alignment = 1.0 - ((pos_diff + neg_diff + neu_diff) / 2.0)

    # Weighted: 60% compound alignment, 40% distribution alignment
    return 0.6 * compound_alignment + 0.4 * distribution_alignment
