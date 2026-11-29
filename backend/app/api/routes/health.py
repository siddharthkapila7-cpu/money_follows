from fastapi import APIRouter, Depends
from app.database.connection import get_db_connection

router = APIRouter()

@router.get('/')
def home():
    return {
        'message' : 'Financial Investigation Agent',
        'status' : 'running'
    }

@router.get('/health')
def health_check():
    return {
        'status' : 'healthy',
    }

@router.get('/db-check')
def database_check(connection = Depends(get_db_connection)):
    with connection.cursor() as cursor:
        cursor.execute(
            'SELECT current_database(), current_user;'
        )
        result = cursor.fetchone()

    return {
        'database' : result[0],
        'user' : result[1],
        'status' : 'connected'
    }