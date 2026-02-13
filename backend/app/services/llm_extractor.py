"""
LLM-based extractor - uses OpenAI or Ollama to parse unstructured meeting notes
and extract structured action items (task, assigned to, deadline).
"""
import json
import logging
from app.schemas.extract import ActionItem
from app.services.regex_extractor import extract as regex_extract

logger = logging.getLogger(__name__)

EXTRACT_PROMPT = """You are an intelligent and aggressive meeting action-item extractor.

Your goal is to extract ALL possible action items from the meeting notes.

DEFINITION OF AN ACTION ITEM: Any sentence that indicates a future responsibility, commitment, planned action, scheduled activity, task assigned, group agreement, or someone expected to do something.

Detect broad commitment patterns including: will, agreed to, plans to, mentioned she/he will, committed to, needs to, is going to, scheduled to, tasked with, intends to, promised to, decided to, coordinating, sending, updating, sharing, reviewing, meeting.

RULES:
1. If a person or group name appears with a future-oriented action, extract it.
2. If one sentence contains multiple actions by the same person, split them into separate tasks.
3. Remove filler words like "mentioned", "stated", "noted".
4. Rewrite each task as a clean action phrase starting with a verb.
5. Every task MUST start with a Capital Letter.
6. Tasks must be concise and grammatically correct.
7. Extract only real time-based deadlines: specific dates (March 1st, February 20), days (Friday, Wednesday), date + time.
8. Do NOT treat conditional phrases like "before launch" as deadlines.
9. If no real deadline exists, return null.
10. Meeting commitments (e.g., team plans to meet) must be extracted.
11. Prefer over-extraction rather than missing an action item.
12. Never return an empty array unless absolutely no future actions exist.

Return ONLY valid JSON array:
[{"task": "", "assigned_to": "", "deadline": null}]

Meeting notes:

"""


def _parse_llm_response(response_text: str, notes: str) -> list[ActionItem]:
    """Parse LLM response into ActionItem list."""
    try:
        text = response_text.strip()
        if "```json" in text:
            text = text.split("```json")[1].split("```")[0].strip()
        elif "```" in text:
            text = text.split("```")[1].split("```")[0].strip()

        data = json.loads(text)
        items = data if isinstance(data, list) else data.get("action_items", [])
        if isinstance(items, dict):
            items = list(items.values())

        result = []
        for item in items:
            if isinstance(item, dict):
                task = str(item.get("task", "")).strip() or "Task"
                person = str(item.get("assigned_to", item.get("person", "Unassigned"))).strip() or "Unassigned"
                dl = item.get("deadline")
                deadline = str(dl).strip() if dl is not None and str(dl).strip() else None
                result.append(ActionItem(task=task, person=person, deadline=deadline))
        return result if result else regex_extract(notes)
    except (json.JSONDecodeError, KeyError, TypeError) as e:
        logger.warning("LLM response parse error: %s", e)
        return regex_extract(notes)


def extract_with_openai(notes: str, api_key: str, model: str = "gpt-4o-mini") -> list[ActionItem]:
    """Extract action items using OpenAI API (structured JSON output)."""
    try:
        from openai import OpenAI

        client = OpenAI(api_key=api_key)
        prompt = EXTRACT_PROMPT + notes

        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"},
            temperature=0.2,
        )
        content = response.choices[0].message.content
        return _parse_llm_response(content, notes)
    except Exception as e:
        logger.warning("OpenAI extraction failed: %s, falling back to regex", e)
        return regex_extract(notes)


def extract_with_ollama(notes: str, base_url: str, model: str = "llama3") -> list[ActionItem]:
    """Extract action items using local Ollama (OpenAI-compatible API)."""
    try:
        from openai import OpenAI

        client = OpenAI(base_url=base_url, api_key="ollama")
        prompt = EXTRACT_PROMPT + notes

        # Ollama may not support response_format; prompt enforces JSON
        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
        )
        content = response.choices[0].message.content
        return _parse_llm_response(content, notes)
    except Exception as e:
        logger.warning("Ollama extraction failed: %s, falling back to regex", e)
        return regex_extract(notes)
