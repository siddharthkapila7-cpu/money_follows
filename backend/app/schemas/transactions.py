from datetime import date
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel

class TransactionRead(BaseModel):
    id : UUID
    amount : Decimal
    transaction_type : str
    transaction_date : date
    merchant : str | None
    description : str | None
    currency : str
    category : str | None

class TransactionListResponse(BaseModel):
    transactions : list[TransactionRead]
    count : int
    limit : int
    offset : int
    