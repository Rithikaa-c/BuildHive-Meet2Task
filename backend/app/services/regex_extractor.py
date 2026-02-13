"""
Aggressive meeting action-item extractor.
Extracts ALL possible action items from meeting notes.
"""
import re
from app.schemas.extract import ActionItem

DAY_NAMES = {"monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"}
MONTH_NAMES = {"january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"}

COMMITMENT_PATTERNS = re.compile(
    r"\b(?:will|agreed\s+to|plans?\s+to|mentioned\s+(?:she|he)\s+will|committed\s+to|"
    r"needs?\s+to|(?:is|are)\s+going\s+to|scheduled\s+to|tasked\s+with|intends?\s+to|"
    r"promised?\s+(?:to\s+)?|decided\s+to|coordinating|sending|updating|sharing|"
    r"reviewing|meeting|follow\s+up|noted\s+(?:that\s+)?)\b",
    re.I
)


def _extract_deadline_from_clause(clause: str) -> str | None:
    """Extract real time-based deadlines only."""
    patterns = [
        r"\bby\s+((?:next|this)\s+(?:Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday)(?:\s+at\s+\d{1,2}\s*(?::\d{2})?\s*(?:AM|PM)?)?)",
        r"\bby\s+(Friday|Monday|Tuesday|Wednesday|Thursday|Saturday|Sunday)\b",
        r"\bby\s+([A-Za-z]+\s+\d{1,2}(?:st|nd|rd|th)?(?:\s*,?\s*\d{4})?)",
        r"\bby\s+(\d{1,2}[/\-\.]\d{1,2}[/\-\.]\d{2,4})",
        r"((?:next|this)\s+(?:Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday)(?:\s+at\s+\d{1,2}\s*(?::\d{2})?\s*(?:AM|PM)?)?)(?=\s+to\s+)",
        r"((?:next|this)\s+(?:Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday))\b",
        r"\bon\s+([A-Za-z]+\s+\d{1,2}(?:st|nd|rd|th)?(?:\s*,?\s*\d{4})?)",
        r"(\d{1,2}[/\-\.]\d{1,2}[/\-\.]\d{2,4})",
        r"([A-Za-z]+\s+\d{1,2}(?:st|nd|rd|th)?(?:\s+\d{4})?)\b",  # February 20, March 1st
        r"(tomorrow|today)",
    ]
    for p in patterns:
        m = re.search(p, clause, re.I)
        if m:
            return m.group(1).strip()
    return None


def _extract_person_from_clause(clause: str) -> str:
    """Extract person or group who committed."""
    patterns = [
        r"(?:the\s+)?[Tt]eam\s+(?:plans|agreed|will)",
        r"([A-Z][a-z]+)\s+(?:mentioned|stated|noted)\s+(?:she|he)\s+will",
        r"([A-Z][a-z]+)\s+(?:mentioned|stated|noted)\s+",
        r"([A-Z][a-z]+)\s+(?:will|agreed\s+to|plans?\s+to|promised|committed\s+to|intends?\s+to)",
        r"([A-Z][a-z]+)\s+to\s+(?:promise|send|update|coordinate|share)",
        r"(?:assigned\s+to|assign\s+to|@)\s+([A-Za-z]+(?:\s+[A-Z][a-z]+)?)",
        r"([A-Z][a-z]+)\s+noted\s+",
        r"[Aa]ll\s+agreed",
    ]
    for p in patterns:
        m = re.search(p, clause, re.I)
        if m:
            try:
                name = (m.group(1) or "Team").strip().lower()
            except (IndexError, AttributeError):
                return "Team"
            if name in ("all", "team", "the"):
                return "Team"
            if name not in DAY_NAMES and name not in MONTH_NAMES:
                return m.group(1).strip()
    return "Unassigned"


def _verb_phrase_to_task(phrase: str) -> str:
    """Convert action phrase to clean task (verb first, capitalized)."""
    phrase = phrase.strip().rstrip(".,")
    if not phrase:
        return ""
    phrase = re.sub(r"^(?:to\s+)?", "", phrase, flags=re.I)
    return phrase[0].upper() + phrase[1:] if phrase else ""


def _extract_tasks_from_clause(clause: str) -> list[str]:
    """Extract one or more tasks from clause. Splits multiple actions."""
    tasks = []
    clause = re.sub(r"\s+", " ", clause)

    # "X mentioned she/he will Y" or "X stated she will Y"
    m = re.search(r"(?:mentioned|stated|noted)\s+(?:she|he)\s+will\s+(.+?)(?:\.|$)", clause, re.I)
    if m:
        tasks.append(_verb_phrase_to_task(m.group(1)))
        return tasks

    # "X agreed to Y" (Y can be send, meet, update, etc.)
    m = re.search(r"agreed\s+to\s+(send|update|share|coordinate|meet|review|finalize|create|prepare)(?:\s+with\s+[^,.]+)?\s+([^,.]+?)(?:\s+by\s+|\s+on\s+|\.|$)", clause, re.I)
    if m:
        tasks.append(_verb_phrase_to_task(f"{m.group(1)} {m.group(2).strip()}"))
        return tasks
    m = re.search(r"agreed\s+to\s+(send\s+[^,.]+?)(?:\s+by\s+|\s+on\s+|\.|$)", clause, re.I)
    if m:
        tasks.append(_verb_phrase_to_task(m.group(1)))
        return tasks
    m = re.search(r"agreed\s+to\s+(meet[^,.]+?)(?:\s+on\s+|\.|$)", clause, re.I)
    if m:
        tasks.append(_verb_phrase_to_task(m.group(1)))
        return tasks

    # "X will Y and Z" - split into two
    m = re.search(r"will\s+([^,.]+?)\s+and\s+([^,.]+?)(?:\s+by\s+|\s+on\s+|\.|$)", clause, re.I)
    if m:
        tasks.append(_verb_phrase_to_task(m.group(1)))
        tasks.append(_verb_phrase_to_task(m.group(2)))
        return tasks

    # "X will Y"
    m = re.search(r"will\s+(update|send|share|coordinate|meet|review|finalize|create|prepare|follow\s+up)(?:\s+with\s+[^,.]+)?\s*([^,.]*?)(?:\s+by\s+|\s+on\s+|\s+next\s+|\s+\d|\.|$)", clause, re.I)
    if m:
        rest = m.group(2).strip()
        task = f"{m.group(1)} {rest}".strip() if rest else m.group(1)
        tasks.append(_verb_phrase_to_task(task))
        return tasks
    m = re.search(r"will\s+(.+?)(?:\s+by\s+|\s+on\s+|\s+next\s+|\s+\d|\.|$)", clause, re.I)
    if m:
        tasks.append(_verb_phrase_to_task(m.group(1)))
        return tasks

    # "plans to meet again on March 1st to finalize everything"
    m = re.search(r"plans?\s+to\s+(meet[^,.]+?to\s+[^,.\n]+)", clause, re.I)
    if m:
        tasks.append(_verb_phrase_to_task(m.group(1)))
        return tasks
    m = re.search(r"plans?\s+to\s+(meet[^,.]+?)(?:\s+on\s+|\.|$)", clause, re.I)
    if m:
        tasks.append(_verb_phrase_to_task(m.group(1)))
        return tasks
    m = re.search(r"plans?\s+to\s+([^,.]+?)(?:\s+on\s+|\.|$)", clause, re.I)
    if m:
        tasks.append(_verb_phrase_to_task(m.group(1)))
        return tasks

    # "promised X" / "promise to X"
    m = re.search(r"promise(?:d)?\s+(?:to\s+)?(?:provide\s+)?(?:an?\s+)?(updated\s+\w+)", clause, re.I)
    if m:
        tasks.append(f"Provide {m.group(1)}")
        return tasks
    m = re.search(r"promise(?:d)?\s+(?:to\s+)?(.+?)(?:\s+by\s+|\.|$)", clause, re.I)
    if m:
        tasks.append(_verb_phrase_to_task(m.group(1)))
        return tasks

    # "noted ... needs to be finalized"
    m = re.search(r"noted\s+(?:that\s+)?(?:the\s+)?(\w+)\s+needs\s+to\s+be\s+finalized", clause, re.I)
    if m:
        tasks.append(f"Finalize {m.group(1).capitalize()}")
        return tasks

    # "agreed to meet ... to approve"
    m = re.search(r"agreed\s+to\s+(meet[^,.]+)", clause, re.I)
    if m:
        tasks.append(_verb_phrase_to_task(m.group(1)))
        return tasks

    # Generic fallback: "X to/ coordin/send/update/share ..."
    m = re.search(r"(?:to\s+)?(coordinate|send|update|share|review|meet)\s+(.+?)(?:\s+by\s+|\s+on\s+|\s+next\s+|\.|$)", clause, re.I)
    if m:
        tasks.append(_verb_phrase_to_task(f"{m.group(1)} {m.group(2).strip()}"))
        return tasks

    return []


def _split_into_clauses(text: str) -> list[str]:
    """Split text into clauses (sentences or sub-clauses with commitments)."""
    text = re.sub(r"\s+", " ", text)
    clauses = re.split(r"[.;]", text)
    result = []
    for c in clauses:
        c = c.strip()
        if len(c) < 10:
            continue
        if COMMITMENT_PATTERNS.search(c):
            for part in re.split(r",\s*(?:prompting|though|and)\s+", c):
                part = part.strip()
                if len(part) > 10 and COMMITMENT_PATTERNS.search(part):
                    result.append(part)
            if c not in result and COMMITMENT_PATTERNS.search(c):
                result.append(c)
    if not result:
        result = [c.strip() for c in clauses if len(c.strip()) > 10]
    return result


def extract(notes: str) -> list[ActionItem]:
    """Extract ALL possible action items. Prefer over-extraction."""
    notes = notes.strip()
    if not notes:
        return []

    action_items: list[ActionItem] = []
    clauses = _split_into_clauses(notes)

    for clause in clauses:
        tasks = _extract_tasks_from_clause(clause)
        if not tasks:
            continue
        person = _extract_person_from_clause(clause)
        deadline = _extract_deadline_from_clause(clause)
        for task in tasks:
            if task:
                action_items.append(ActionItem(task=task, person=person, deadline=deadline))

    return action_items[:25]
