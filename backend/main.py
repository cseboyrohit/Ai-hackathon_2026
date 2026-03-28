"""
MailMind — Smart Email Triage System
FastAPI Backend Entry Point
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import classify, stats, health

app = FastAPI(
    title="MailMind API",
    description="Smart Email Triage System — Classifies, prioritizes, and auto-replies to emails",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS — allow frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(health.router, tags=["Health"])
app.include_router(classify.router, prefix="/api", tags=["Classification"])
app.include_router(stats.router, prefix="/api", tags=["Stats"])
