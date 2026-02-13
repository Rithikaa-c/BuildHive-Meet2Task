# Meet2Task – Meeting Notes Action Item Extractor

A web application that extracts action items, responsible persons, and deadlines from unstructured meeting notes.

## Tech Stack

- **Frontend:** React + Tailwind CSS (Vite)
- **Backend:** Python (FastAPI)
- **Extraction:** OpenAI API, Ollama (local LLM), or regex fallback

## Project Structure

```
Meet2Task/
├── backend/          # FastAPI backend
│   ├── app/
│   │   ├── main.py
│   │   ├── core/config.py
│   │   ├── routers/
│   │   ├── schemas/
│   │   └── services/   # extractor, llm_extractor, regex_extractor
│   └── requirements.txt
├── frontend/         # React + Tailwind frontend
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── App.jsx
│   │   └── main.jsx
│   └── package.json
└── README.md
```

## Setup & Run

### Backend

```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

- Frontend: http://localhost:5173
- Backend API: http://localhost:8000
- API docs: http://localhost:8000/docs

The frontend proxies `/api` requests to the backend, so both must be running for the Dashboard extract feature to work.

## Extraction Modes

| Mode | Description |
|------|-------------|
| **regex** (default) | Pattern-based extraction, works offline, no API key |
| **openai** | Uses OpenAI API for better extraction from unstructured text. Set `EXTRACTOR_MODE=openai` and `OPENAI_API_KEY=sk-...` |
| **ollama** | Uses local Ollama. Run `ollama run llama3`, then set `EXTRACTOR_MODE=ollama` |
