from datetime import date
from decimal import Decimal
from uuid import UUID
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

class OverallSpendingResponse(BaseModel):
    previous_month: date | None
    current_month: date | None
    previous_month_spent: Decimal
    current_month_spent: Decimal
    change: Decimal

class LargestCategoryIncreasesResponse(BaseModel):
    increases: list[CategorySpendingChange]


class SpendingInvestigationReport(BaseModel):
    currency: str
    previous_month: date
    current_month: date
    previous_month_spent: Decimal
    current_month_spent: Decimal
    change: Decimal
    largest_increases: list[CategorySpendingChange]


class SpendingInvestigationResponse(BaseModel):
    reports: list[SpendingInvestigationReport]


class LargestTransactionRead(BaseModel):
    id: UUID
    transaction_date: date
    amount: Decimal
    currency: str
    merchant: str | None
    description: str | None
    category: str
    month: date


class LargestTransactionsResponse(BaseModel):
    transactions: list[LargestTransactionRead]