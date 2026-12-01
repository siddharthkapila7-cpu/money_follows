from uuid import UUID
from psycopg import Connection

from psycopg.rows import dict_row

def fetch_monthly_spending(
        connection : Connection,
        user_id : UUID,
        months : int,
) -> list[dict]:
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

    return results



def fetch_category_spending(
    connection: Connection,
    user_id: UUID,
) -> list[dict]:
    query = """
        SELECT
            DATE_TRUNC(
                'month',
                t.transaction_date
            )::date AS month,
            COALESCE(c.name, 'Uncategorized') AS category,
            t.currency,
            SUM(t.amount) AS total_spent,
            COUNT(*) AS transaction_count
        FROM transactions AS t
        LEFT JOIN categories AS c
            ON t.category_id = c.id
        WHERE
            t.user_id = %s
            AND t.transaction_type = 'expense'
            AND t.transaction_date >= (
                DATE_TRUNC('month', CURRENT_DATE)
                - INTERVAL '12 month'
            )
            AND t.transaction_date < (
                DATE_TRUNC('month', CURRENT_DATE)
                + INTERVAL '1 month'
            )
        GROUP BY
            DATE_TRUNC('month', t.transaction_date),
            COALESCE(c.name, 'Uncategorized'),
            t.currency
        ORDER BY
            month,
            category,
            t.currency;
    """

    with connection.cursor(row_factory=dict_row) as cursor:
        cursor.execute(query, (user_id,))
        results = cursor.fetchall()

    return results
