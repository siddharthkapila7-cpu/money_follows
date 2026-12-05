from datetime import date
from uuid import UUID

from fastapi import APIRouter, Depends
from psycopg import Connection

from app.agents.orchestrator import run_investigation
from app.database.connection import get_db_connection
from app.core.dependencies import get_current_user
from app.schemas.agent import (
    InvestigationRequest,
    InvestigationResponse
)

router = APIRouter(
    prefix='/agent',
    tags=['Agent']
)

@router.post(
    '/investigate',
    response_model=InvestigationResponse
)
def investigate(
    request : InvestigationRequest,
    connection : Connection = Depends(get_db_connection),
    current_user : dict = Depends(get_current_user)
):
        current_month = request.current_month.replace(day=1)

        if current_month.month == 1:
            previous_month = date(current_month.year - 1, 12, 1)
        else:
            previous_month = date(
                current_month.year,
                current_month.month - 1,
                1,
            )

        answer = run_investigation(
            connection=connection,
            user_id=UUID(str(current_user["id"])),
            previous_month=previous_month,
            current_month=current_month,
            question=request.question,
        )

        return InvestigationResponse(
            answer=answer,
            current_month=current_month,
        )