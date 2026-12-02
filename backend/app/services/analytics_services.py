from psycopg import Connection
from uuid import UUID
from decimal import Decimal, ROUND_HALF_UP
from datetime import date


from app.repositories.analytics_repo import (
    fetch_monthly_spending,
    fetch_category_spending,
    fetch_largest_transactions_for_months,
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
    current_month: date | None = None,
) -> list[dict]:
    # If no month is supplied, use the current calendar month.
    if current_month is None:
        today = date.today()
        current_month = date(today.year, today.month, 1)
    else:
        # Normalize the supplied date to the first day of its month.
        current_month = date(
            current_month.year,
            current_month.month,
            1,
        )

    # Calculate the previous calendar month.
    if current_month.month == 1:
        previous_month = date(
            current_month.year - 1,
            12,
            1,
        )
    else:
        previous_month = date(
            current_month.year,
            current_month.month - 1,
            1,
        )

    rows = fetch_category_spending(
        connection=connection,
        user_id=user_id,
        previous_month=previous_month,
        current_month=current_month,
    )

    spending = {}

    for row in rows:
        key = (
            row["month"],
            row["category"],
            row["currency"],
        )
        spending[key] = row["total_spent"]

    # Include categories that appeared in either month.
    category_keys = {
        (row["category"], row["currency"])
        for row in rows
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

    results.sort(
        key=lambda item: item["change"],
        reverse=True,
    )

    return results


def get_overall_spending(
    connection: Connection,
    user_id: UUID,
    current_month : date
) -> dict:
    comparisons = compare_category_spending(
        connection=connection,
        user_id=user_id,
        current_month=current_month
    )

    if not comparisons:
        return {
            "previous_month": None,
            "current_month": None,
            "previous_month_spent": Decimal("0.00"),
            "current_month_spent": Decimal("0.00"),
            "change": Decimal("0.00"),
        }

    previous_total = sum(
        (
            item["previous_month_spent"]
            for item in comparisons
        ),
        Decimal("0.00"),
    )

    current_total = sum(
        (
            item["current_month_spent"]
            for item in comparisons
        ),
        Decimal("0.00"),
    )

    return {
        "previous_month": comparisons[0]["previous_month"],
        "current_month": comparisons[0]["current_month"],
        "previous_month_spent": previous_total,
        "current_month_spent": current_total,
        "change": current_total - previous_total,
    }


def get_largest_category_increases(
    connection: Connection,
    user_id: UUID,
    limit: int = 3,
    current_month: date | None = None,
) -> list[dict]:
    
    comparisons = compare_category_spending(
    connection=connection,
    user_id=user_id,
    current_month=current_month,
)

    increases = [
        item
        for item in comparisons
        if item["change"] > Decimal("0.00")
    ]

    return increases[:limit]



def build_spending_investigation(
    connection: Connection,
    user_id: UUID,
    limit: int = 3,
    current_month: date | None = None,
) -> list[dict]:
    
    comparisons = compare_category_spending(
        connection=connection,
        user_id=user_id,
        current_month=current_month,
    )

    if not comparisons:
        return []

    currency_groups = {}

    for item in comparisons:
        currency = item["currency"]

        if currency not in currency_groups:
            currency_groups[currency] = {
                "currency": currency,
                "previous_month": item["previous_month"],
                "current_month": item["current_month"],
                "previous_month_spent": Decimal("0.00"),
                "current_month_spent": Decimal("0.00"),
                "largest_increases": [],
            }

        group = currency_groups[currency]

        group["previous_month_spent"] += (
            item["previous_month_spent"]
        )

        group["current_month_spent"] += (
            item["current_month_spent"]
        )

        if item["change"] > Decimal("0.00"):
            group["largest_increases"].append(item)

    reports = []

    for group in currency_groups.values():
        group["change"] = (
            group["current_month_spent"]
            - group["previous_month_spent"]
        )

        group["largest_increases"].sort(
            key=lambda item: item["change"],
            reverse=True,
        )

        group["largest_increases"] = (
            group["largest_increases"][:limit]
        )

        reports.append(group)

    reports.sort(
        key=lambda item: item["change"],
        reverse=True,
    )

    return reports


def get_largest_transactions(
    connection: Connection,
    user_id: UUID,
    current_month: date | None = None,
    limit_per_month: int = 10,
) -> list[dict]:
    if current_month is None:
        today = date.today()
        current_month = date(today.year, today.month, 1)
    else:
        current_month = date(
            current_month.year,
            current_month.month,
            1,
        )

    if current_month.month == 1:
        previous_month = date(
            current_month.year - 1,
            12,
            1,
        )
    else:
        previous_month = date(
            current_month.year,
            current_month.month - 1,
            1,
        )

    return fetch_largest_transactions_for_months(
        connection=connection,
        user_id=user_id,
        previous_month=previous_month,
        current_month=current_month,
        limit_per_month=limit_per_month,
    )
