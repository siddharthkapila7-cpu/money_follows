from uuid import UUID
from datetime import date
from fastapi import APIRouter, Depends, Query
from psycopg import Connection
from psycopg.rows import dict_row

from app.database.connection import get_db_connection
from app.schemas.analytics import (
    MonthlyAnalyticsResponse, 
    CategoryComparisonResponse, 
    OverallSpendingResponse, 
    LargestCategoryIncreasesResponse,
    SpendingInvestigationResponse,
    LargestTransactionsResponse,
    )
from app.services.analytics_services import (
    get_monthly_spending, 
    compare_category_spending, 
    get_overall_spending,
    get_largest_category_increases,
    build_spending_investigation,
    get_largest_transactions,
    )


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
    current_month: date | None = None,
    connection: Connection = Depends(get_db_connection),
):
    comparisons = compare_category_spending(
        connection=connection,
        user_id=user_id,
        current_month=current_month,
    )

    return {"comparisons": comparisons}


@router.get(
    "/overall-change",
    response_model=OverallSpendingResponse,
)
def get_overall_change(
    user_id: UUID,
    current_month : date | None = None,
    connection: Connection = Depends(get_db_connection),
):
    result = get_overall_spending(
        connection=connection,
        user_id=user_id,
        current_month=current_month
    )

    return result


@router.get(
    "/largest-increases",
    response_model=LargestCategoryIncreasesResponse,
)
def get_largest_increases(
    user_id: UUID,
    limit: int = Query(default=3, ge=1, le=10),
    current_month: date | None = None,
    connection: Connection = Depends(get_db_connection),
):
    increases = get_largest_category_increases(
        connection=connection,
        user_id=user_id,
        limit=limit,
        current_month=current_month
    )

    return {"increases": increases}


@router.get(
    "/investigation-report",
    response_model=SpendingInvestigationResponse,
)
def get_investigation_report(
    user_id: UUID,
    limit: int = Query(default=3, ge=1, le=10),
    connection: Connection = Depends(get_db_connection),
    current_month: date | None = None,
):
    reports = build_spending_investigation(
        connection=connection,
        user_id=user_id,
        limit=limit,
        current_month=current_month
    )

    return {"reports": reports}
