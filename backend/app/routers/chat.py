"""
Chat router - simple AI chatbot for basic questions about Meet2Task.
"""
from fastapi import APIRouter
from pydantic import BaseModel, Field

router = APIRouter(prefix="/chat", tags=["chat"])


class ChatRequest(BaseModel):
    message: str = Field(..., description="User message")


class ChatResponse(BaseModel):
    reply: str = Field(..., description="Bot reply")


# Simple Q&A knowledge base for basic questions
QA = [
    (r"what\s+is\s+meet2task|meet\s*2\s*task", "Meet2Task is a Meeting Notes Action Item Extractor. It extracts tasks, responsible persons, and deadlines from unstructured meeting notes."),
    (r"how\s+(?:do\s+i\s+)?(?:use|extract)", "Paste your meeting notes in the Dashboard text area and click 'Extract Action Items'. The app will list all tasks with who is assigned and deadlines."),
    (r"what\s+(?:does|can)\s+(?:it\s+)?do", "Meet2Task extracts action items from meeting notes: tasks, who is assigned to each task, and deadlines. You can paste unstructured text and get structured results."),
    (r"format|output\s+format|json", "Each action item has: task (description), assigned_to (person responsible), and deadline (date or null if not stated)."),
    (r"login|sign\s+up|account", "Use the Login or Sign Up buttons in the navbar to create an account or sign in. The Dashboard is where you extract action items."),
    (r"dashboard|where\s+to\s+paste", "Go to the Dashboard page. You'll see a text area for meeting notes. Paste your notes there and click 'Extract Action Items' to see results."),
    (r"deadline|null", "If no deadline is clearly mentioned in the notes, the deadline will be null. Only real time-based deadlines (dates, days) are extracted."),
    (r"hi|hello|hey", "Hello! How can I help you with Meet2Task today?"),
    (r"help|support", "I can answer basic questions about Meet2Task. Try asking: What is Meet2Task? How do I use it? What format does it output?"),
    (r"thanks|thank\s+you", "You're welcome! Let me know if you have any other questions."),
    (r"bye|goodbye", "Goodbye! Happy extracting."),
]


def _get_reply(message: str) -> str:
    """Match user message to knowledge base and return reply."""
    import re
    msg = message.strip().lower()
    if not msg:
        return "Please type a question."
    for pattern, reply in QA:
        if re.search(pattern, msg, re.I):
            return reply
    return "I can answer basic questions about Meet2Task. Try asking: 'What is Meet2Task?', 'How do I use it?', or 'What does it do?'"


@router.post("", response_model=ChatResponse)
async def chat(request: ChatRequest) -> ChatResponse:
    """Handle chat messages and return bot reply."""
    reply = _get_reply(request.message)
    return ChatResponse(reply=reply)
