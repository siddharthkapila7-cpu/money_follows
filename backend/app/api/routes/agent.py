from datetime import date
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query
from psycopg import Connection

from app.agents.orchestrator import run_investigation
from app.database.connection import get_db_connection
from app.core.dependencies import get_current_user
from app.schemas.agent import (
    InvestigationRequest,
    InvestigationResponse,
    InvestigationSummary,
    InvestigationDetail,
    AgentMessageResponse,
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

@router.get(
    "/investigations",
    response_model=list[InvestigationSummary]
)
def get_investigations(
    connection: Connection = Depends(get_db_connection),
    current_user: dict = Depends(get_current_user),
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
):
    user_id = UUID(str(current_user["id"]))

    query = """
        SELECT
            i.id,
            i.current_month,
            i.created_at,
            (
                SELECT m.content
                FROM agent_messages AS m
                WHERE m.investigation_id = i.id
                AND m.role = 'user'
                ORDER BY m.created_at ASC, m.id ASC
                LIMIT 1
            ) AS question
        FROM investigations AS i
        WHERE i.user_id = %s
        ORDER BY i.created_at DESC
        LIMIT %s OFFSET %s;
    """

    with connection.cursor() as cursor:
        cursor.execute(query, (user_id, limit, offset))
        investigations = cursor.fetchall()

    return [
        InvestigationSummary(
            id=row[0],
            current_month=row[1],
            created_at=row[2],
            question=row[3],
        )
        for row in investigations
    ]

@router.get(
    "/investigations/{investigation_id}",
    response_model=InvestigationDetail
)
def get_investigation(
    investigation_id: UUID,
    connection: Connection = Depends(get_db_connection),
    current_user: dict = Depends(get_current_user),
):
    user_id = UUID(str(current_user["id"]))

    with connection.cursor() as cursor:
        cursor.execute(
            """
            SELECT id, current_month, created_at
            FROM investigations
            WHERE id = %s AND user_id = %s;
            """,
            (investigation_id, user_id)
        )

        investigation = cursor.fetchone()

        if investigation is None:
            raise HTTPException(
                status_code=404,
                detail="Investigation not found."
            )

        cursor.execute(
            """
            SELECT id, role, content, created_at
            FROM agent_messages
            WHERE investigation_id = %s
            ORDER BY created_at ASC, id ASC;
            """,
            (investigation_id,)
        )

        messages = cursor.fetchall()

    return InvestigationDetail(
        id=investigation[0],
        current_month=investigation[1],
        created_at=investigation[2],
        messages=[
            AgentMessageResponse(
                id=message[0],
                role=message[1],
                content=message[2],
                created_at=message[3],
            )
            for message in messages
        ]
    )