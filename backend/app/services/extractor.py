"""
Extraction service - orchestration layer.
Chooses LLM (OpenAI/Ollama) or regex based on configuration.
"""
from app.schemas.extract import ActionItem
from app.core.config import (
    EXTRACTOR_MODE,
    OPENAI_API_KEY,
    OPENAI_MODEL,
    OLLAMA_BASE_URL,
    OLLAMA_MODEL,
)
from app.services.regex_extractor import extract as regex_extract
from app.services.llm_extractor import extract_with_openai, extract_with_ollama


def extract(notes: str) -> list[ActionItem]:
    """
    Extract action items from unstructured meeting notes.
    Uses LLM when configured, otherwise falls back to regex.
    """
    notes = (notes or "").strip()
    if not notes:
        return []

    if EXTRACTOR_MODE == "openai" and OPENAI_API_KEY:
        return extract_with_openai(notes, OPENAI_API_KEY, OPENAI_MODEL)

    if EXTRACTOR_MODE == "ollama":
        return extract_with_ollama(notes, OLLAMA_BASE_URL, OLLAMA_MODEL)

    return regex_extract(notes)
