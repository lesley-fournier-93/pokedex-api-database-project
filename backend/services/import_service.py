from backend.database import get_connection
from backend.services.pokeapi_service import (
    fetch_pokemon_from_api,
    fetch_species_from_api,
    parse_pokemon_payload,
)


def import_pokemon(limit: int = 12, start_id: int = 387):
    imported = 0
    failed = 0

    insert_query = '''
        INSERT INTO raw_pokemon (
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
            sprite_url,
            artwork_url,
            abilities,
            hidden_ability,
            genus,
            description
        )
        VALUES (
            %(pokemon_id)s,
            %(name)s,
            %(height)s,
            %(weight)s,
            %(base_experience)s,
            %(primary_type)s,
            %(secondary_type)s,
            %(hp)s,
            %(attack)s,
            %(defense)s,
            %(special_attack)s,
            %(special_defense)s,
            %(speed)s,
            %(sprite_url)s,
            %(artwork_url)s,
            %(abilities)s,
            %(hidden_ability)s,
            %(genus)s,
            %(description)s
        )
        ON CONFLICT (pokemon_id)
        DO UPDATE SET
            name = EXCLUDED.name,
            height = EXCLUDED.height,
            weight = EXCLUDED.weight,
            base_experience = EXCLUDED.base_experience,
            primary_type = EXCLUDED.primary_type,
            secondary_type = EXCLUDED.secondary_type,
            hp = EXCLUDED.hp,
            attack = EXCLUDED.attack,
            defense = EXCLUDED.defense,
            special_attack = EXCLUDED.special_attack,
            special_defense = EXCLUDED.special_defense,
            speed = EXCLUDED.speed,
            sprite_url = EXCLUDED.sprite_url,
            artwork_url = EXCLUDED.artwork_url,
            abilities = EXCLUDED.abilities,
            hidden_ability = EXCLUDED.hidden_ability,
            genus = EXCLUDED.genus,
            description = EXCLUDED.description,
            loaded_at = CURRENT_TIMESTAMP;
    '''

    end_id = start_id + limit

    with get_connection() as conn:
        with conn.cursor() as cur:
            for pokemon_id in range(start_id, end_id):
                try:
                    payload = fetch_pokemon_from_api(pokemon_id)
                    species_payload = fetch_species_from_api(pokemon_id)
                    pokemon = parse_pokemon_payload(payload, species_payload)
                    cur.execute(insert_query, pokemon)
                    imported += 1
                except Exception:
                    failed += 1

            cur.execute(
                '''
                INSERT INTO import_logs (
                    source_name,
                    start_id,
                    import_limit,
                    records_imported,
                    records_failed
                )
                VALUES (%s, %s, %s, %s, %s);
                ''',
                ("PokéAPI", start_id, limit, imported, failed)
            )

        conn.commit()

    return {
        "status": "completed",
        "source": "PokéAPI",
        "start_id": start_id,
        "requested_limit": limit,
        "records_imported": imported,
        "records_failed": failed,
    }


def get_import_logs():
    query = '''
        SELECT
            import_id,
            source_name,
            start_id,
            import_limit,
            records_imported,
            records_failed,
            imported_at
        FROM import_logs
        ORDER BY imported_at DESC
        LIMIT 30;
    '''

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query)
            return cur.fetchall()
