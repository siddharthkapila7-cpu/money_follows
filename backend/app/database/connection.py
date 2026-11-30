from collections.abc import Generator
import psycopg


from app.core.config import settings

def get_db_connection() -> Generator[psycopg.Connection, None, None]:
    with psycopg.connect(
        host=settings.db_host,
        port=settings.db_port,
        dbname=settings.db_name,
        user=settings.db_user,
        password=settings.db_password,
    ) as connection:
        yield connection
