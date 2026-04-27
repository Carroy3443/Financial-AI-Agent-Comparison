# Financial AI Agent Comparison

**Credit Analyst Response Scoring System**

A web application that compares AI-generated credit analysis narratives against human analyst baselines and evaluates them using a multi-dimensional NLP scoring pipeline.

## Project Overview

This system evaluates how closely an AI agent can replicate the language, reasoning, and factual accuracy of experienced financial analysts when assessing creditworthiness using the **5 Cs of Credit** framework (Character, Capacity, Capital, Collateral, Conditions).

The scoring pipeline uses three cutting-edge NLP technologies — **Sentence-Transformers (SBERT)**, **BERTScore**, and **spaCy Named Entity Recognition** — to measure semantic meaning, writing quality, and factual accuracy independently.

### Key Features

- **15 Borrower Profiles**: 12 professional analyst baselines + 3 lay-person profiles (ESL, informal, limited English)
- **AI Narrative Generation**: GPT-4o-mini via LangChain with structured 5 Cs prompting
- **Multi-Dimensional Scoring**: 6 metrics across semantic, linguistic, and factual dimensions
- **Side-by-Side Comparison**: AI and human narratives with per-section breakdowns
- **Profile Type Analysis**: Compare professional vs. lay-person baseline quality

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | React 18 + TypeScript + Vite + Tailwind CSS + shadcn/ui |
| Backend | Python 3.11 + FastAPI |
| AI Generation | OpenAI GPT-4o-mini via LangChain |
| Semantic Similarity | Sentence-Transformers (`all-MiniLM-L6-v2`) |
| Text Evaluation | BERTScore (`distilbert-base-uncased`) — Precision / Recall / F1 |
| Entity Extraction | spaCy NER (`en_core_web_sm`) — Financial factual accuracy |
| Sentiment Analysis | VADER (NLTK) |
| Deployment | Fly.io (backend) + Vercel (frontend) |

## Scoring Formula

```
Overall = 30% SBERT + 20% Sentiment + 15% Completeness + 20% BERTScore F1 + 15% NER Accuracy
```

| Metric | Weight | What It Measures |
|--------|--------|-----------------|
| SBERT Similarity | 30% | Do the narratives say the same thing? (semantic meaning) |
| Sentiment Alignment | 20% | Do they share the same tone and risk assessment? |
| Section Completeness | 15% | Does the AI cover all 5 Cs that the human did? |
| BERTScore F1 | 20% | How well does the AI writing match? (token-level quality) |
| NER Factual Accuracy | 15% | Did the AI get the dollar amounts, percentages, and entities right? |

## Project Structure

```
Financial-AI-Agent-Comparison/
├── backend/                    # FastAPI backend
│   ├── app/
│   │   ├── main.py             # FastAPI app + routes + SPA serving
│   │   ├── routers/            # API route handlers
│   │   │   ├── comparison.py   # /api/compare endpoint
│   │   │   └── samples.py      # /api/samples endpoints
│   │   ├── services/
│   │   │   ├── scorer.py       # NLP scoring pipeline (SBERT, BERTScore, spaCy, VADER)
│   │   │   └── generator.py    # LangChain + OpenAI narrative generation
│   │   ├── models/
│   │   │   └── schemas.py      # Pydantic request/response models
│   │   └── data/
│   │       └── sample_profiles.py  # 15 borrower profiles (12 pro + 3 lay-person)
│   ├── Dockerfile
│   ├── fly.toml                # Fly.io deployment config
│   └── pyproject.toml
├── frontend/                   # React frontend
│   ├── src/
│   │   ├── App.tsx             # Main app: profile selection, analysis UI
│   │   ├── components/
│   │   │   ├── ScoreDashboard.tsx  # Scoring metrics display
│   │   │   ├── NarrativePanel.tsx  # Side-by-side narrative comparison
│   │   │   └── ApplicantCard.tsx   # Borrower profile summary card
│   │   ├── services/api.ts     # API client with 120s timeout
│   │   └── types/index.ts      # TypeScript type definitions
│   └── package.json
└── docs/                       # Project documentation
```

## Getting Started

### Prerequisites

- Python 3.11+
- Node.js 18+
- OpenAI API key

### Backend Setup

```bash
cd backend
pip install poetry
poetry install

# Download spaCy NER model
poetry run python -m spacy download en_core_web_sm

cp .env.example .env
# Add your OPENAI_API_KEY to .env

poetry run uvicorn app.main:app --reload
```

The backend runs at `http://localhost:8000`. First request will take ~15-20s while ML models (SBERT, BERTScore, spaCy) load into memory.

### Frontend Setup

```bash
cd frontend
npm install
cp .env.example .env
npm run dev
```

The frontend runs at `http://localhost:5173`.

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/compare` | Generate AI narrative + score against human baseline |
| GET | `/api/samples` | List all 15 borrower profiles |
| GET | `/api/samples/{id}` | Get a specific profile with human narrative |
| GET | `/api/health` | Health check |

## Sample Data

- **15 borrower profiles** across 6 loan types and 3 risk levels
- Credit scores ranging from 580 to 810
- **12 professional analyst** baselines with formal financial language
- **3 lay-person baselines**: Carlos Mendez (ESL), Jayden Brooks (informal/slang), Anh Tran (limited English)

## Live Deployment

- **Frontend**: Deployed on Vercel (auto-deploys from main)
- **Backend**: Deployed on Fly.io (4GB performance VM)

## Course Information

- **Course**: AIML 4970 — AI/ML Capstone, Spring 2026
- **University**: University of Nebraska Omaha
- **Student**: Carlos Arroyo Sandoval

## License

This project is for educational purposes as part of the AIML 4970 Capstone course at UNO.
