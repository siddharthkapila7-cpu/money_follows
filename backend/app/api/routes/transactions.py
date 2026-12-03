from uuid import UUID
from fastapi import APIRouter, Depends, Query
from psycopg import Connection
from psycopg.rows import dict_row



from app.database.connection import get_db_connection
from app.schemas.transactions import TransactionListResponse
from app.core.dependencies import get_current_user

router = APIRouter(
    prefix='/transactions',
    tags=['transactions']
)

@router.get('', response_model=TransactionListResponse)
def get_transactions(
    current_user: dict = Depends(get_current_user),
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    connection : Connection = Depends(get_db_connection),
):
    user_id = current_user["id"]
    query = """
            SELECT
            t.id,
            t.amount AS amount,
            t.transaction_type,
            t.transaction_date,
            t.merchant,
            t.description,
            t.currency,
            c.name AS category
        FROM transactions AS t
        LEFT JOIN categories AS c
            ON t.category_id = c.id
        WHERE t.user_id = %s
        ORDER BY t.transaction_date DESC, t.created_at DESC;
    """

    with connection.cursor(row_factory=dict_row) as cursor:
        cursor.execute(query, (user_id, ))
        transactions = cursor.fetchall()

    return {
        'transactions' : transactions,
        'count' : len(transactions),
        'limit': limit,
        'offset': offset,
    }

