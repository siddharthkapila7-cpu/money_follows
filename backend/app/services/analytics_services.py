from psycopg import Connection
from uuid import UUID
from decimal import Decimal, ROUND_HALF_UP


from app.repositories.analytics_repo import (
    fetch_monthly_spending,
    fetch_category_spending
)

def get_monthly_spending(
        connection : Connection,
        user_id : UUID,
        months : int
) -> list[dict]:
    results = fetch_monthly_spending(
        connection=connection,
        user_id=user_id,
        months=months
    )
    return results


def compare_category_spending(
    connection: Connection,
    user_id: UUID,
) -> list[dict]:
    rows = fetch_category_spending(
        connection=connection,
        user_id=user_id,
    )

    # Find the latest two months that contain transactions.
    available_months = sorted({
        row["month"] for row in rows
    })

    if len(available_months) < 2:
        return []

    previous_month = available_months[-2]
    current_month = available_months[-1]

    # Store totals using (month, category, currency) as the key.
    spending = {}

    for row in rows:
        key = (
            row["month"],
            row["category"],
            row["currency"],
        )

        spending[key] = row["total_spent"]

    # Compare categories across the two selected months.
    category_keys = {
        (row["category"], row["currency"])
        for row in rows
        if row["month"] in (
            previous_month,
            current_month,
        )
    }

    results = []

    for category, currency in category_keys:
        previous_total = spending.get(
            (previous_month, category, currency),
            Decimal("0.00"),
        )

        current_total = spending.get(
            (current_month, category, currency),
            Decimal("0.00"),
        )

        change = current_total - previous_total

        if previous_total == 0:
            percentage_change = None
        else:
            percentage_change = (
                change / previous_total * Decimal("100")
            ).quantize(
                Decimal("0.01"),
                rounding=ROUND_HALF_UP,
            )

        results.append({
            "category": category,
            "currency": currency,
            "previous_month": previous_month,
            "current_month": current_month,
            "previous_month_spent": previous_total,
            "current_month_spent": current_total,
            "change": change,
            "percentage_change": percentage_change,
        })

    # Largest increases appear first.
    results.sort(
        key=lambda item: item["change"],
        reverse=True,
    )

    return results
