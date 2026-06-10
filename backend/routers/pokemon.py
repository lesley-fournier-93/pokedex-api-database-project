from fastapi import APIRouter, Query
from backend.services.pokemon_service import (
    get_all_pokemon,
    get_pokemon_by_name,
    get_pokemon_by_id,
    get_available_types,
)

router = APIRouter(prefix="/pokemon", tags=["Pokémon"])


@router.get("")
def all_pokemon(
    type_name: str | None = None,
    search: str | None = None,
    sort_by: str = "pokemon_id",
    sort_dir: str = "asc",
    limit: int = Query(default=60, ge=1, le=200),
    min_id: int | None = Query(default=None, ge=1, le=1025),
    max_id: int | None = Query(default=None, ge=1, le=1025),
):
    return get_all_pokemon(
        type_name=type_name,
        search=search,
        sort_by=sort_by,
        sort_dir=sort_dir,
        limit=limit,
        min_id=min_id,
        max_id=max_id,
    )


@router.get("/types")
def pokemon_types():
    return get_available_types()


@router.get("/id/{pokemon_id}")
def pokemon_detail_by_id(pokemon_id: int):
    return get_pokemon_by_id(pokemon_id)


@router.get("/{name}")
def pokemon_detail(name: str):
    return get_pokemon_by_name(name)
