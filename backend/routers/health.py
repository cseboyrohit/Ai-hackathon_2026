"""
/ — GET  Health check
"""

from fastapi import APIRouter

router = APIRouter()


@router.get("/")
def health_check():
    return {
        "status": "✅ running",
        "project": "MailMind — Smart Email Triage System",
        "version": "1.0.0",
        "endpoints": {
            "classify":  "POST /api/classify",
            "emails":    "GET  /api/emails",
            "stats":     "GET  /api/stats",
            "docs":      "GET  /docs",
            "redoc":     "GET  /redoc"
        }
    }
