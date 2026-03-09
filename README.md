# Financial AI Agent Comparison

**Credit Analyst Response Scoring System**

A web-based application that compares AI-generated credit analysis narratives against human analyst narratives and scores the linguistic differences between them.

## Project Overview

This system helps evaluate how closely an AI agent can replicate the language, reasoning, and decision-making patterns of experienced financial analysts when assessing a borrower's creditworthiness using the **5 Cs of Credit** framework (Character, Capacity, Capital, Collateral, Conditions).

### Key Features

- **Borrower Profile Input**: Enter financial data or select from sample profiles
- **AI Narrative Generation**: Generates credit narratives using OpenAI GPT via LangChain
- **Side-by-Side Comparison**: Displays AI and human analyst narratives together
- **Scoring Dashboard**: Quantifies differences using semantic similarity, sentiment alignment, and section completeness metrics

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | React + TypeScript + Tailwind CSS + shadcn/ui |
| Backend | Python FastAPI |
| AI/NLP | OpenAI GPT (via LangChain), sentence-transformers, spaCy |
| Scoring | Cosine similarity, sentiment analysis, section completeness |

## Project Structure

```
AI-Capstone/
├── backend/                # FastAPI backend
│   ├── app/
│   │   ├── main.py         # FastAPI application entry point
│   │   ├── routers/        # API route handlers
│   │   ├── services/       # Business logic (AI generation, scoring)
│   │   ├── models/         # Pydantic data models
│   │   └── data/           # Sample borrower profiles & narratives
│   ├── pyproject.toml
│   └── .env.example
├── frontend/               # React frontend
│   ├── src/
│   │   ├── components/     # React components
│   │   ├── pages/          # Page components
│   │   ├── services/       # API client
│   │   └── types/          # TypeScript types
│   ├── package.json
│   └── .env.example
├── docs/                   # Project documentation
│   └── AI_Capstone_Project_Requirements_Document.docx
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.11+
- Node.js 18+
- OpenAI API key (optional - mock mode available for demo)

### Backend Setup

```bash
cd backend
pip install poetry
poetry install
cp .env.example .env
# Edit .env to add your OPENAI_API_KEY (optional)
poetry run fastapi dev app/main.py
```

The backend will be available at `http://localhost:8000`.

### Frontend Setup

```bash
cd frontend
npm install
cp .env.example .env
npm run dev
```

The frontend will be available at `http://localhost:5173`.

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/generate` | Generate AI credit narrative from borrower data |
| POST | `/api/compare` | Compare AI and human narratives, return scores |
| GET | `/api/samples` | Get list of sample borrower profiles |
| GET | `/api/samples/{id}` | Get a specific sample profile with human narrative |
| GET | `/api/health` | Health check |

## Scoring Metrics

- **Semantic Similarity**: Cosine similarity of sentence embeddings between AI and human narratives
- **Sentiment Alignment**: Comparison of sentiment polarity and subjectivity
- **Section Completeness**: Coverage of 5 Cs sections in AI vs. human narrative
- **Overall Score**: Weighted composite of all metrics

## Course Information

- **Course**: AIML 4970 - AI/ML Capstone, Spring 2026
- **Instructor**: Prof. Parvathi Chundi
- **Team**: Financial AI Agent Comparison
- **Member**: Carlos Arroyo Sandoval

## License

This project is for educational purposes as part of the AIML 4970 Capstone course at UNO.
