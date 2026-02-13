"""
Pydantic schemas for the extract endpoint.
Defines the structure of requests and responses.
"""
from pydantic import BaseModel, Field


class ExtractRequest(BaseModel):
    """Request body for meeting notes extraction."""
    notes: str = Field(..., description="Raw meeting notes text to extract action items from")


class ActionItem(BaseModel):
    """Single action item extracted from meeting notes."""
    task: str = Field(..., description="The action item or task description")
    person: str = Field(..., description="The person who committed to the task")
    deadline: str | None = Field(None, description="Deadline if explicitly stated, else null")


class ExtractResponse(BaseModel):
    """Response containing extracted action items."""
    action_items: list[ActionItem] = Field(..., description="List of extracted action items")
