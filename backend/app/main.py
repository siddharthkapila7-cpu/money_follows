from fastapi import FastAPI
from app.api.routes.health import router as health_router
from app.api.routes.transactions import router as transactions_router
from app.api.routes.analytics import router as analytics_router
from app.api.routes.auth import router as auth_router
from app.api.routes.agent import router as agent_router

app = FastAPI(
    title="Money follows",
    description="Financial investigation agent",
    version="0.1.0"
)

app.include_router(health_router)
app.include_router(transactions_router)
app.include_router(analytics_router)
app.include_router(auth_router)
app.include_router(agent_router)