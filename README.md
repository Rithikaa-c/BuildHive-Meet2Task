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


