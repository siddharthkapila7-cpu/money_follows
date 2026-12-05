from datetime import date
from pydantic import BaseModel, Field

class InvestigationRequest(BaseModel):
    question : str = Field(
        min_length=3,
        max_length=1000
    )
    current_month : date

class InvestigationResponse(BaseModel):
    answer : str
    current_month : date

