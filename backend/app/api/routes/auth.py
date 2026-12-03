from fastapi import APIRouter, Depends, HTTPException, status
from psycopg.rows import dict_row

from app.core.security import hash_password, verify_password, create_access_token
from app.database.connection import get_db_connection
from app.schemas.auth import UserRead, UserRegister, UserLogin, TokenResponse


router = APIRouter(prefix='/auth', tags=['Authentication'])

@router.post(
    '/register',
    response_model=UserRead,
    status_code=status.HTTP_201_CREATED,
)
def register_user(
    user : UserRegister,
    connection = Depends(get_db_connection)
):
    email = user.email.strip().lower()
    hashed_password = hash_password(user.password)

    query = """
    INSERT INTO users (email, password_hash)
    VALUES (%s, %s)
    RETURNING id, email, created_at;                
    """

    try:
        with connection.cursor(row_factory=dict_row) as cursor:
            cursor.execute(query, (email, hashed_password))
            new_user = cursor.fetchone()
        connection.commit()
        return new_user
    except Exception as error:
        connection.rollback()
        if getattr(error, "sqlstate", None) == "23505":
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="An account with this email already exists.",
            )

        raise

@router.post("/login", response_model=TokenResponse)
def login_user(
    user: UserLogin,
    connection=Depends(get_db_connection),
):
    email = user.email.strip().lower()

    with connection.cursor(row_factory=dict_row) as cursor:
        cursor.execute(
            """
            SELECT id, password_hash
            FROM users
            WHERE email = %s;
            """,
            (email,),
        )

        existing_user = cursor.fetchone()

    if existing_user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password.",
        )

    password_is_valid = verify_password(
        user.password,
        existing_user["password_hash"],
    )

    if not password_is_valid:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password.",
        )

    access_token = create_access_token(str(existing_user["id"]))

    return {
        "access_token": access_token,
        "token_type": "bearer",
    }
