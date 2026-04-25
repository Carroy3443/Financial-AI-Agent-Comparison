"""
Narrative comparison and scoring service — Phase 3.

Scoring pipeline:
  1. Sentence-Transformers (SBERT) — deep semantic similarity
  2. VADER sentiment alignment
  3. BERTScore — precision / recall / F1 at the token level
  4. spaCy NER — financial-entity factual accuracy
  5. Section completeness (5 Cs detection)
"""

import logging
import re

import nltk
import spacy
from bert_score import score as bert_score_fn
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from sentence_transformers import SentenceTransformer

from app.models.schemas import CompareResponse, ScoreBreakdown, SectionScore

logger = logging.getLogger(__name__)

# ── NLTK bootstrap ──────────────────────────────────────────────────
try:
    nltk.data.find("sentiment/vader_lexicon.zip")
except LookupError:
    nltk.download("vader_lexicon", quiet=True)

# ── Singletons (loaded once, reused across requests) ────────────────
_vader = SentimentIntensityAnalyzer()
_sbert_model: SentenceTransformer | None = None
_spacy_nlp: spacy.language.Language | None = None

FIVE_CS_SECTIONS = [
    "Character", "Capacity", "Capital", "Collateral", "Conditions",
]


def _get_sbert() -> SentenceTransformer:
    global _sbert_model  # noqa: PLW0603
    if _sbert_model is None:
        logger.info("Loading Sentence-Transformers model (all-MiniLM-L6-v2)…")
        _sbert_model = SentenceTransformer("all-MiniLM-L6-v2")
    return _sbert_model


def _get_spacy() -> spacy.language.Language:
    global _spacy_nlp  # noqa: PLW0603
    if _spacy_nlp is None:
        logger.info("Loading spaCy en_core_web_sm model…")
        _spacy_nlp = spacy.load("en_core_web_sm")
    return _spacy_nlp


# ====================================================================
# Public API
# ====================================================================

async def compare_narratives(
    ai_narrative: str, human_narrative: str,
) -> CompareResponse:
    """Compare AI and human narratives using the full Phase-3 pipeline."""
    ai_sections = _parse_sections(ai_narrative)
    human_sections = _parse_sections(human_narrative)

    section_scores: list[SectionScore] = []
    for section_name in FIVE_CS_SECTIONS:
        ai_content = ai_sections.get(section_name, "")
        human_content = human_sections.get(section_name, "")

        similarity = _compute_sbert_similarity(ai_content, human_content)
        sentiment = _compute_sentiment_alignment(ai_content, human_content)
        bs_p, bs_r, bs_f1 = _compute_bert_score_section(ai_content, human_content)
        ner_acc = _compute_factual_accuracy(ai_content, human_content)

        section_scores.append(
            SectionScore(
                section_name=section_name,
                ai_content=ai_content,
                human_content=human_content,
                semantic_similarity=similarity,
                sentiment_alignment=sentiment,
                present_in_ai=bool(ai_content.strip()),
                present_in_human=bool(human_content.strip()),
                bert_score_precision=bs_p,
                bert_score_recall=bs_r,
                bert_score_f1=bs_f1,
                factual_accuracy=ner_acc,
            )
        )

    # ── Aggregate scores ────────────────────────────────────────────
    valid = [
        s for s in section_scores
        if s.present_in_ai and s.present_in_human
    ]

    avg_similarity = (
        sum(s.semantic_similarity for s in valid) / len(valid) if valid else 0.0
    )
    avg_sentiment = (
        sum(s.sentiment_alignment for s in valid) / len(valid) if valid else 0.0
    )
    avg_bert_p = (
        sum(s.bert_score_precision for s in valid) / len(valid) if valid else 0.0
    )
    avg_bert_r = (
        sum(s.bert_score_recall for s in valid) / len(valid) if valid else 0.0
    )
    avg_bert_f1 = (
        sum(s.bert_score_f1 for s in valid) / len(valid) if valid else 0.0
    )
    avg_factual = (
        sum(s.factual_accuracy for s in valid) / len(valid) if valid else 0.0
    )

    human_sections_present = sum(1 for s in section_scores if s.present_in_human)
    both_present = sum(
        1 for s in section_scores if s.present_in_ai and s.present_in_human
    )
    completeness = (
        both_present / human_sections_present if human_sections_present > 0 else 0.0
    )

    # Updated overall formula (Phase 3):
    #   30% SBERT similarity + 20% sentiment + 15% completeness
    #   + 20% BERTScore F1 + 15% factual accuracy
    overall = (
        0.30 * avg_similarity
        + 0.20 * avg_sentiment
        + 0.15 * completeness
        + 0.20 * avg_bert_f1
        + 0.15 * avg_factual
    )

    scores = ScoreBreakdown(
        semantic_similarity=round(avg_similarity, 4),
        sentiment_alignment=round(avg_sentiment, 4),
        section_completeness=round(completeness, 4),
        overall_score=round(overall, 4),
        bert_score_precision=round(avg_bert_p, 4),
        bert_score_recall=round(avg_bert_r, 4),
        bert_score_f1=round(avg_bert_f1, 4),
        factual_accuracy=round(avg_factual, 4),
    )

    return CompareResponse(
        ai_narrative=ai_narrative,
        human_narrative=human_narrative,
        scores=scores,
        section_scores=section_scores,
    )


# ====================================================================
# Section parser
# ====================================================================

def _parse_sections(narrative: str) -> dict[str, str]:
    """Parse a narrative into 5 Cs sections."""
    sections: dict[str, str] = {}
    current_section: str | None = None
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
                sections[current_section] = "\n".join(current_content).strip()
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
        sections[current_section] = "\n".join(current_content).strip()

    return sections


# ====================================================================
# 1. Sentence-Transformers (SBERT) semantic similarity
# ====================================================================

def _compute_sbert_similarity(text_a: str, text_b: str) -> float:
    """Compute cosine similarity using SBERT all-MiniLM-L6-v2 embeddings."""
    if not text_a.strip() or not text_b.strip():
        return 0.0
    try:
        model = _get_sbert()
        embeddings = model.encode([text_a, text_b], convert_to_tensor=True)
        from sentence_transformers.util import cos_sim
        similarity = cos_sim(embeddings[0], embeddings[1]).item()
        return max(0.0, min(1.0, similarity))
    except Exception:
        logger.exception("SBERT similarity failed")
        return 0.0


# ====================================================================
# 2. VADER sentiment alignment (unchanged from Phase 2)
# ====================================================================

def _compute_sentiment_alignment(text_a: str, text_b: str) -> float:
    """
    Compare sentiment polarity and distribution between two texts
    using NLTK VADER. Returns 0-1.
    """
    if not text_a.strip() or not text_b.strip():
        return 0.0

    scores_a = _vader.polarity_scores(text_a)
    scores_b = _vader.polarity_scores(text_b)

    compound_diff = abs(scores_a["compound"] - scores_b["compound"])
    compound_alignment = 1.0 - (compound_diff / 2.0)

    pos_diff = abs(scores_a["pos"] - scores_b["pos"])
    neg_diff = abs(scores_a["neg"] - scores_b["neg"])
    neu_diff = abs(scores_a["neu"] - scores_b["neu"])
    distribution_alignment = 1.0 - ((pos_diff + neg_diff + neu_diff) / 2.0)

    return 0.6 * compound_alignment + 0.4 * distribution_alignment


# ====================================================================
# 3. BERTScore — precision / recall / F1
# ====================================================================

def _compute_bert_score_section(
    text_a: str, text_b: str,
) -> tuple[float, float, float]:
    """BERTScore (precision, recall, F1) for a single section pair."""
    if not text_a.strip() or not text_b.strip():
        return 0.0, 0.0, 0.0
    try:
        p, r, f1 = bert_score_fn(
            [text_a], [text_b],
            lang="en", verbose=False,
            model_type="distilbert-base-uncased",
        )
        return (
            max(0.0, min(1.0, p.item())),
            max(0.0, min(1.0, r.item())),
            max(0.0, min(1.0, f1.item())),
        )
    except Exception:
        logger.exception("BERTScore section-level failed")
        return 0.0, 0.0, 0.0


# ====================================================================
# 4. spaCy NER — financial-entity factual accuracy
# ====================================================================

_MONEY_RE = re.compile(r"\$[\d,]+(?:\.\d{1,2})?")
_PCT_RE = re.compile(r"\d+\.?\d*\s*%")


def _extract_financial_entities(text: str) -> set[str]:
    """
    Extract dollar amounts, percentages, and named entities from text
    using spaCy NER combined with regex patterns.
    """
    entities: set[str] = set()

    # Regex-based extraction for dollar amounts and percentages
    for m in _MONEY_RE.finditer(text):
        normalized = m.group().replace(",", "")
        normalized = re.sub(r"\.00$", "", normalized)
        entities.add(normalized)
    for m in _PCT_RE.finditer(text):
        entities.add(m.group().replace(" ", ""))

    # spaCy NER for additional entities
    nlp = _get_spacy()
    doc = nlp(text)
    for ent in doc.ents:
        if ent.label_ in ("MONEY", "PERCENT", "CARDINAL", "QUANTITY"):
            normalized = ent.text.replace(",", "").replace(" ", "")
            normalized = re.sub(r"\.00$", "", normalized)
            entities.add(normalized)

    return entities


def _compute_factual_accuracy(ai_text: str, human_text: str) -> float:
    """
    Measure how many financial entities in the human narrative are
    also present in the AI narrative. Returns recall of human entities
    found in AI text (0-1).
    """
    if not ai_text.strip() or not human_text.strip():
        return 0.0

    try:
        human_entities = _extract_financial_entities(human_text)
        if not human_entities:
            return 1.0  # nothing to match

        ai_entities = _extract_financial_entities(ai_text)
        matched = human_entities & ai_entities
        return len(matched) / len(human_entities)
    except Exception:
        logger.exception("NER factual accuracy failed")
        return 0.0
