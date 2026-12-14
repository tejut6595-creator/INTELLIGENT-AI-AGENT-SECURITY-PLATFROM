"""
SentinelAI Backend — FastAPI Application
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.api.routes import dashboard, agents, threats, events, approvals, incidents, risk, agent_task

app = FastAPI(
    title="SentinelAI Security Platform API",
    version=settings.APP_VERSION,
    description="Intelligent AI Agent Security Platform — Backend API",
    docs_url="/api/docs",
    redoc_url="/api/redoc",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routes
app.include_router(dashboard.router, prefix="/api")
app.include_router(agents.router, prefix="/api")
app.include_router(threats.router, prefix="/api")
app.include_router(events.router, prefix="/api")
app.include_router(approvals.router, prefix="/api")
app.include_router(incidents.router, prefix="/api")
app.include_router(risk.router, prefix="/api")
app.include_router(agent_task.router, prefix="/api")


@app.get("/api/health")
async def health_check():
    return {
        "status": "operational",
        "platform": "SentinelAI",
        "version": settings.APP_VERSION,
        "components": {
            "policy_engine": "operational",
            "detection_engine": "operational",
            "ml_anomaly_model": "operational",
            "approval_system": "operational",
            "audit_logger": "operational",
        },
    }


@app.get("/")
async def root():
    return {"message": "SentinelAI API — see /api/docs for documentation"}
