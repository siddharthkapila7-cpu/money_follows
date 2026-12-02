from uuid import UUID
from psycopg import Connection
from datetime import date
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
    previous_month: date,
    current_month: date,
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
            AND t.transaction_date >= %s
            AND t.transaction_date < (
                DATE_TRUNC('month', %s::date)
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
        cursor.execute(
            query,
            (
                user_id,
                previous_month,
                current_month,
            ),
        )
        results = cursor.fetchall()

    return results


def fetch_largest_transactions_for_months(
    connection: Connection,
    user_id: UUID,
    previous_month: date,
    current_month: date,
    limit_per_month: int = 10,
) -> list[dict]:
    query = """
        WITH ranked_transactions AS (
            SELECT
                t.id,
                t.transaction_date,
                t.amount,
                t.currency,
                t.merchant,
                t.description,
                COALESCE(c.name, 'Uncategorized') AS category,
                DATE_TRUNC(
                    'month',
                    t.transaction_date
                )::date AS month,
                ROW_NUMBER() OVER (
                    PARTITION BY
                        DATE_TRUNC(
                            'month',
                            t.transaction_date
                        ),
                        t.currency
                    ORDER BY
                        t.amount DESC,
                        t.transaction_date DESC
                ) AS transaction_rank
            FROM transactions AS t
            LEFT JOIN categories AS c
                ON t.category_id = c.id
            WHERE
                t.user_id = %s
                AND t.transaction_type = 'expense'
                AND t.transaction_date >= %s
                AND t.transaction_date < (
                    DATE_TRUNC('month', %s::date)
                    + INTERVAL '1 month'
                )
        )
        SELECT
            id,
            transaction_date,
            amount,
            currency,
            merchant,
            description,
            category,
            month
        FROM ranked_transactions
        WHERE transaction_rank <= %s
        ORDER BY
            month,
            currency,
            amount DESC;
    """

    with connection.cursor(row_factory=dict_row) as cursor:
        cursor.execute(
            query,
            (
                user_id,
                previous_month,
                current_month,
                limit_per_month,
            ),
        )
        results = cursor.fetchall()

    return results
