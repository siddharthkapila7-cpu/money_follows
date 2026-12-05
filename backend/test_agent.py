
from datetime import date
from uuid import UUID

from app.agents.orchestrator import run_investigation
from app.database.connection import get_db_connection


user_id = UUID("2089f520-ec8c-4de8-9619-35e2d959b6eb")

connection_generator = get_db_connection()
connection = next(connection_generator)

try:
    answer = run_investigation(
        connection=connection,
        user_id=user_id,
        previous_month=date(2026, 10, 1),
        current_month=date(2026, 11, 1),
        question="Why did my spending increase in November?",
    )

    print("\nFINANCIAL INVESTIGATION RESULT\n")
    print(answer)

finally:
    connection_generator.close()
