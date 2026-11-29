from fastapi import APIRouter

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