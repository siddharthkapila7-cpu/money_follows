from uuid import UUID

from fastapi import APIRouter, Depends, Query
from psycopg import Connection
from psycopg.rows import dict_row

from app.database.connection import get_db_connection
from app.schemas.analytics import MonthlyAnalyticsResponse

router = APIRouter(
    prefix='/analytics',
    tags=['analytics']
)

@router.get(
    '/monthly', 
    response_model=MonthlyAnalyticsResponse
)
def get_monthly_analytics(
    user_id : UUID,
    months : int = Query(default=6, ge=1, le=60),
    connection : Connection = Depends(get_db_connection)
):
        query = """
        SELECT
            DATE_TRUNC(
                'month',
                t.transaction_date
            )::date AS month,
            SUM(t.amount) AS total_spent,
            t.currency,
            COUNT(*) AS transaction_count
        FROM transactions AS t
        WHERE
            t.user_id = %s
            AND t.transaction_type = 'expense'
            AND t.transaction_date >= (
                DATE_TRUNC('month', CURRENT_DATE)
                - (%s - 1) * INTERVAL '1 month'
            )
            AND t.transaction_date < (
                DATE_TRUNC('month', CURRENT_DATE)
                + INTERVAL '1 month'
            )
        GROUP BY
            DATE_TRUNC('month', t.transaction_date),
            t.currency
        ORDER BY
            month,
            t.currency;
    """
        
        with connection.cursor(row_factory=dict_row) as cursor:
                cursor.execute(query, (user_id, months))
                results = cursor.fetchall()

        return {'months' : results}
