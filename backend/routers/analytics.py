from fastapi import APIRouter
from backend.services.analytics_service import (
    get_overview_stats,
    get_type_distribution,
    get_top_attack,
    get_top_speed,
    get_average_stats_by_type,
)

router = APIRouter(prefix="/analytics", tags=["Analytics"])


@router.get("/overview")
def overview():
    return get_overview_stats()


@router.get("/type-distribution")
def type_distribution():
    return get_type_distribution()


@router.get("/top-attack")
def top_attack(limit: int = 10):
    return get_top_attack(limit)


@router.get("/top-speed")
def top_speed(limit: int = 10):
    return get_top_speed(limit)


@router.get("/average-stats-by-type")
def average_stats_by_type():
    return get_average_stats_by_type()
