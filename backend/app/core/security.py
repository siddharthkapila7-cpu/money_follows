from pwdlib import PasswordHash
from datetime import datetime, timedelta, timezone
import jwt

from app.core.config import settings

password_hash = PasswordHash.recommended()

def hash_password(password : str):
    return password_hash.hash(password)

def verify_password(password: str, hashed_password: str):
    return password_hash.verify(password, hashed_password)

def create_access_token(user_id : str) -> str:
    expires_at = datetime.now(timezone.utc) + timedelta(minutes=30)

    payload = {
        'sub' : user_id,
        'exp' : expires_at
    }

    token = jwt.encode(
        payload,
        settings.jwt_secret_key,
        algorithm='HS256'
    )
    return token

