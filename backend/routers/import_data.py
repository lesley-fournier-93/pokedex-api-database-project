from fastapi import APIRouter, Query
from backend.services.import_service import import_pokemon, get_import_logs
from backend.services.pipeline_service import run_clean_transformation, run_reporting_views
from backend.services.quality_service import run_quality_checks

router = APIRouter(prefix="/import", tags=["Import"])


@router.post("/pokemon")
def import_pokemon_data(
    limit: int = Query(default=12, ge=1, le=1025),
    start_id: int = Query(default=387, ge=1, le=1025),
):
    result = import_pokemon(limit=limit, start_id=start_id)
    run_clean_transformation()
    run_reporting_views()
    run_quality_checks()
    return result


@router.get("/logs")
def import_logs():
    return get_import_logs()
