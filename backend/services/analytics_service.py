from backend.database import get_connection


def get_overview_stats():
    query = '''
        SELECT
            COUNT(*) AS total_pokemon,
            COUNT(DISTINCT primary_type) AS primary_types,
            ROUND(AVG(height), 2) AS avg_height,
            ROUND(AVG(weight), 2) AS avg_weight,
            MAX(attack) AS max_attack,
            MAX(speed) AS max_speed
        FROM clean_pokemon;
    '''

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query)
            return cur.fetchone()


def get_type_distribution():
    query = '''
        SELECT primary_type, COUNT(*) AS pokemon_count
        FROM clean_pokemon
        GROUP BY primary_type
        ORDER BY pokemon_count DESC;
    '''

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query)
            return cur.fetchall()


def get_top_attack(limit: int = 10):
    query = '''
        SELECT pokemon_id, name, primary_type, attack, artwork_url
        FROM clean_pokemon
        ORDER BY attack DESC
        LIMIT %s;
    '''

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query, (limit,))
            return cur.fetchall()


def get_top_speed(limit: int = 10):
    query = '''
        SELECT pokemon_id, name, primary_type, speed, artwork_url
        FROM clean_pokemon
        ORDER BY speed DESC
        LIMIT %s;
    '''

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query, (limit,))
            return cur.fetchall()


def get_average_stats_by_type():
    query = '''
        SELECT
            primary_type,
            ROUND(AVG(hp), 2) AS avg_hp,
            ROUND(AVG(attack), 2) AS avg_attack,
            ROUND(AVG(defense), 2) AS avg_defense,
            ROUND(AVG(special_attack), 2) AS avg_special_attack,
            ROUND(AVG(special_defense), 2) AS avg_special_defense,
            ROUND(AVG(speed), 2) AS avg_speed
        FROM clean_pokemon
        GROUP BY primary_type
        ORDER BY primary_type;
    '''

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query)
            return cur.fetchall()
