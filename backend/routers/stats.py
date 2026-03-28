"""
/api/stats — GET
"""

from fastapi import APIRouter
from models.schemas import StatsResponse
from utils.database import get_stats

router = APIRouter()


@router.get("/stats", response_model=StatsResponse)
def get_statistics():
    return get_stats()
