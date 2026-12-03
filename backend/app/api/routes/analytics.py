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
from app.core.dependencies import get_current_user 


router = APIRouter(
    prefix='/analytics',
    tags=['analytics']
)

@router.get(
    '/monthly', 
    response_model=MonthlyAnalyticsResponse
)
def get_monthly_analytics(
    current_user: dict = Depends(get_current_user),
    months: int = Query(default=6, ge=1, le=60),
    connection: Connection = Depends(get_db_connection),
):
    user_id = current_user["id"]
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
    current_user: dict = Depends(get_current_user),
    current_month: date | None = None,
    connection: Connection = Depends(get_db_connection),
):
    user_id = current_user["id"]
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
    current_user: dict = Depends(get_current_user),
    current_month : date | None = None,
    connection: Connection = Depends(get_db_connection),
):
    user_id = current_user["id"]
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
    current_user: dict = Depends(get_current_user),
    limit: int = Query(default=3, ge=1, le=10),
    current_month: date | None = None,
    connection: Connection = Depends(get_db_connection),
):
    user_id = current_user["id"]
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
    current_user: dict = Depends(get_current_user),
    limit: int = Query(default=3, ge=1, le=10),
    connection: Connection = Depends(get_db_connection),
    current_month: date | None = None,
):
    user_id = current_user["id"]
    reports = build_spending_investigation(
        connection=connection,
        user_id=user_id,
        limit=limit,
        current_month=current_month
    )

    return {"reports": reports}
