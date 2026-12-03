from uuid import UUID

import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from psycopg.rows import dict_row

from app.core.config import settings
from app.database.connection import get_db_connection

bearer_scheme = HTTPBearer(auto_error=False)

def get_current_user(
        credentials : HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
        connection = Depends(get_db_connection)
):
    if credentials is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail='Authorization required',
            headers={'WWW-Authenticate' : 'Bearer'},
        )
    token = credentials.credentials

    try:
        payload = jwt.decode(
            token,
            settings.jwt_secret_key,
            algorithms=['HS256'],
        )
        user_id = UUID(payload['sub'])
    except (jwt.InvalidTokenError, ValueError, KeyError):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    query = """
            SELECT id, email, created_at
            FROM users
            WHERE id = %s;
            """
    
    with connection.cursor(row_factory=dict_row) as cursor:
        cursor.execute(
            query, (user_id,),
        )

        current_user = cursor.fetchone()

    if current_user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User does not exist",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return current_user
