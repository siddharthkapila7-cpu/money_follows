import psycopg

from app.core.config import settings


def test_database_connection():
    print("Connecting to database...")

    with psycopg.connect(
        host=settings.db_host,
        port=settings.db_port,
        dbname=settings.db_name,
        user=settings.db_user,
        password=settings.db_password,
    ) as connection:

        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT current_database(), current_user;"
            )

            result = cursor.fetchone()

            print("Database:", result[0])
            print("User:", result[1])

    print("Database connection test completed.")


if __name__ == "__main__":
    test_database_connection()

# users.id =  2089f520-ec8c-4de8-9619-35e2d959b6eb
# categories.id =  1