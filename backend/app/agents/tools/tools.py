
from datetime import date
from psycopg import Connection

from app.services.analytics_services import (
    build_spending_investigation,
)


def investigate_spending(
    connection: Connection,
    user_id: str,
    current_month: date,
) -> dict:
    """
    Investigate spending changes between two months.

    Returns structured financial evidence including
    overall spending changes, category comparisons,
    and largest transactions.
    """

    return build_spending_investigation(
        connection=connection,
        user_id=user_id,
        current_month=current_month,
    )
