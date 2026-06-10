from backend.database import get_connection


def get_all_pokemon(
    type_name: str | None = None,
    search: str | None = None,
    sort_by: str = "pokemon_id",
    sort_dir: str = "asc",
    limit: int = 60,
    min_id: int | None = None,
    max_id: int | None = None,
):
    allowed_sort_columns = {
        "pokemon_id": "pokemon_id",
        "name": "name",
        "attack": "attack",
        "defense": "defense",
        "speed": "speed",
        "base_experience": "base_experience",
        "height": "height",
        "weight": "weight",
    }

    sort_column = allowed_sort_columns.get(sort_by, "pokemon_id")
    direction = "DESC" if sort_dir.lower() == "desc" else "ASC"

    query = f'''
        SELECT
            pokemon_id,
            name,
            height,
            weight,
            base_experience,
            primary_type,
            secondary_type,
            hp,
            attack,
            defense,
            special_attack,
            special_defense,
            speed,
            total_stats,
            sprite_url,
            artwork_url,
            abilities,
            hidden_ability,
            genus,
            description
        FROM clean_pokemon
        WHERE (%s IS NULL OR primary_type = %s OR secondary_type = %s)
          AND (%s IS NULL OR name ILIKE %s OR CAST(pokemon_id AS TEXT) = %s)
          AND (%s IS NULL OR pokemon_id >= %s)
          AND (%s IS NULL OR pokemon_id <= %s)
        ORDER BY {sort_column} {direction}
        LIMIT %s;
    '''

    search_pattern = f"%{search}%" if search else None
    exact_id = search if search and search.isdigit() else None

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                query,
                (
                    type_name,
                    type_name,
                    type_name,
                    search,
                    search_pattern,
                    exact_id,
                    min_id,
                    min_id,
                    max_id,
                    max_id,
                    limit,
                ),
            )
            return cur.fetchall()


def get_pokemon_by_id(pokemon_id: int):
    query = "SELECT * FROM clean_pokemon WHERE pokemon_id = %s LIMIT 1;"

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query, (pokemon_id,))
            return cur.fetchone()


def get_pokemon_by_name(name: str):
    query = "SELECT * FROM clean_pokemon WHERE name ILIKE %s LIMIT 1;"

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query, (name,))
            return cur.fetchone()


def get_available_types():
    query = '''
        SELECT DISTINCT primary_type AS type_name
        FROM clean_pokemon
        WHERE primary_type IS NOT NULL
        UNION
        SELECT DISTINCT secondary_type AS type_name
        FROM clean_pokemon
        WHERE secondary_type IS NOT NULL
        ORDER BY type_name;
    '''

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query)
            return cur.fetchall()
