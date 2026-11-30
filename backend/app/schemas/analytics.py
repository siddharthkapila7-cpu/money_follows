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

