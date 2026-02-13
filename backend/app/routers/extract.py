"""
Extract router - handles action item extraction from meeting notes.
Delegates to extraction service (LLM or regex).
"""
from fastapi import APIRouter
from app.schemas.extract import ExtractRequest, ExtractResponse
from app.services.extractor import extract

router = APIRouter(prefix="/extract", tags=["extract"])


@router.post("", response_model=ExtractResponse)
async def extract_action_items(request: ExtractRequest) -> ExtractResponse:
    """
    Extract action items from raw meeting notes.
    Uses LLM (OpenAI/Ollama) when configured, else regex fallback.
    """
    action_items = extract(request.notes)
    return ExtractResponse(action_items=action_items)
