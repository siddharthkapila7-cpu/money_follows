from datetime import date
from decimal import Decimal

from pydantic import BaseModel

class MonthlySpending(BaseModel):
    month : date
    total_spent : Decimal
    currency : str
    transaction_count : int

class MonthlyAnalyticsResponse(BaseModel):
    months : list[MonthlySpending]


class CategorySpendingChange(BaseModel):
    category: str
    currency: str
    previous_month: date
    current_month: date
    previous_month_spent: Decimal
    current_month_spent: Decimal
    change: Decimal
    percentage_change: Decimal | None


class CategoryComparisonResponse(BaseModel):
    comparisons: list[CategorySpendingChange]
