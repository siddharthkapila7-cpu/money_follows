
from datetime import date, datetime
from uuid import UUID

from pydantic import BaseModel, Field


class InvestigationRequest(BaseModel):
    question: str = Field(
        min_length=3,
        max_length=1000
    )
    current_month: date


class InvestigationResponse(BaseModel):
    answer: str
    current_month: date


class InvestigationSummary(BaseModel):
    id: UUID
    current_month: date
    created_at: datetime
    question: str


class AgentMessageResponse(BaseModel):
    id: UUID
    role: str
    content: str
    created_at: datetime


class InvestigationDetail(BaseModel):
    id: UUID
    current_month: date
    created_at: datetime
    messages: list[AgentMessageResponse]
