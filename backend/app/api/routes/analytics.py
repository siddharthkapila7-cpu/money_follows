from uuid import UUID

from fastapi import APIRouter, Depends, Query
from psycopg import Connection
from psycopg.rows import dict_row

from app.database.connection import get_db_connection
from app.schemas.analytics import MonthlyAnalyticsResponse, CategoryComparisonResponse
from app.services.analytics_services import get_monthly_spending, compare_category_spending


router = APIRouter(
    prefix='/analytics',
    tags=['analytics']
)

@router.get(
    '/monthly', 
    response_model=MonthlyAnalyticsResponse
)
def get_monthly_analytics(
    user_id: UUID,
    months: int = Query(default=6, ge=1, le=60),
    connection: Connection = Depends(get_db_connection),
):
    results = get_monthly_spending(
        connection=connection,
        user_id=user_id,
        months=months,
    )

    return {"months": results}


@router.get(
    "/category-comparison",
    response_model=CategoryComparisonResponse,
)
def get_category_comparison(
    user_id: UUID,
    connection: Connection = Depends(get_db_connection),
):
    comparisons = compare_category_spending(
        connection=connection,
        user_id=user_id,
    )

    return {"comparisons": comparisons}


