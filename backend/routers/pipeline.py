from fastapi import APIRouter
from backend.services.pipeline_service import create_database_objects, run_clean_transformation, run_reporting_views
from backend.services.quality_service import run_quality_checks, get_quality_results

router = APIRouter(prefix="/pipeline", tags=["Pipeline"])


@router.post("/setup")
def setup_database():
    return create_database_objects()


@router.post("/clean")
def clean_data():
    return run_clean_transformation()


@router.post("/views")
def create_views():
    return run_reporting_views()


@router.post("/quality-checks")
def quality_checks():
    return run_quality_checks()


@router.get("/quality-results")
def quality_results():
    return get_quality_results()
