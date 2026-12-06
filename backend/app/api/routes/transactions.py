import csv
import io

from datetime import date
from decimal import Decimal, InvalidOperation

from fastapi import UploadFile, File, HTTPException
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
        t.amount,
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
    ORDER BY t.transaction_date DESC, t.created_at DESC
    LIMIT %s OFFSET %s;
"""

    with connection.cursor(row_factory=dict_row) as cursor:
        cursor.execute(query, (user_id, limit, offset))
        transactions = cursor.fetchall()

    return {
        'transactions' : transactions,
        'count' : len(transactions),
        'limit': limit,
        'offset': offset,
    }

@router.post("/upload")
def upload_transactions(
    file: UploadFile = File(...),
    current_user: dict = Depends(get_current_user),
    connection: Connection = Depends(get_db_connection),
):
    if not file.filename.lower().endswith(".csv"):
        raise HTTPException(
            status_code=400,
            detail="Only CSV files are supported."
        )

    try:
        content = file.file.read().decode("utf-8-sig")
    except UnicodeDecodeError:
        raise HTTPException(
            status_code=400,
            detail="The CSV file must use UTF-8 encoding."
        )

    reader = csv.DictReader(io.StringIO(content))

    required_columns = {
        "date",
        "amount",
        "type",
        "category",
        "merchant",
        "description",
    }

    if not reader.fieldnames or not required_columns.issubset(
        set(reader.fieldnames)
    ):
        raise HTTPException(
            status_code=400,
            detail="CSV must contain: date, amount, type, category, merchant, description."
        )

    validated_rows = []

    for row_number, row in enumerate(reader, start=2):
        try:
            transaction_date = date.fromisoformat(row["date"].strip())
            amount = Decimal(row["amount"].strip())

            if not amount.is_finite() or amount <= 0:
                raise ValueError("Amount must be a positive number.")

            transaction_type = row["type"].strip().lower()

            if transaction_type not in {"expense", "income"}:
                raise ValueError("Type must be expense or income.")

            category = row["category"].strip()

            if not category:
                raise ValueError("Category cannot be empty.")

            validated_rows.append({
                "date": transaction_date,
                "amount": amount,
                "type": transaction_type,
                "category": category,
                "merchant": row["merchant"].strip() or None,
                "description": row["description"].strip() or None,
            })

        except (ValueError, InvalidOperation, AttributeError):
            raise HTTPException(
                status_code=400,
                detail=f"Invalid data in CSV row {row_number}."
            )

    if not validated_rows:
        raise HTTPException(
            status_code=400,
            detail="The CSV file contains no transactions."
        )

    user_id = current_user["id"]

    with connection.cursor() as cursor:
        for transaction in validated_rows:

            cursor.execute(
                """
                INSERT INTO categories (name)
                VALUES (%s)
                ON CONFLICT (name)
                DO UPDATE SET name = EXCLUDED.name
                RETURNING id;
                """,
                (transaction["category"],)
            )

            category_id = cursor.fetchone()[0]

            cursor.execute(
                """
                INSERT INTO transactions (
                    user_id,
                    category_id,
                    amount,
                    transaction_type,
                    transaction_date,
                    merchant,
                    description,
                    currency
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s, 'INR');
                """,
                (
                    user_id,
                    category_id,
                    transaction["amount"],
                    transaction["type"],
                    transaction["date"],
                    transaction["merchant"],
                    transaction["description"],
                )
            )

    return {
        "message": "Transactions uploaded successfully.",
        "imported_count": len(validated_rows),
    }