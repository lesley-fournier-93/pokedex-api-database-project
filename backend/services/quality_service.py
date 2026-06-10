from backend.database import get_connection


QUALITY_CHECKS = [
    {
        "name": "pokemon_without_name",
        "query": "SELECT COUNT(*) AS failed_rows FROM clean_pokemon WHERE name IS NULL OR TRIM(name) = '';",
    },
    {
        "name": "pokemon_without_primary_type",
        "query": "SELECT COUNT(*) AS failed_rows FROM clean_pokemon WHERE primary_type IS NULL OR TRIM(primary_type) = '';",
    },
    {
        "name": "invalid_height_or_weight",
        "query": "SELECT COUNT(*) AS failed_rows FROM clean_pokemon WHERE height <= 0 OR weight <= 0;",
    },
    {
        "name": "invalid_base_stats",
        "query": '''
            SELECT COUNT(*) AS failed_rows
            FROM clean_pokemon
            WHERE hp <= 0
               OR attack <= 0
               OR defense <= 0
               OR special_attack <= 0
               OR special_defense <= 0
               OR speed <= 0;
        ''',
    },
    {
        "name": "duplicate_pokemon_ids",
        "query": '''
            SELECT COUNT(*) AS failed_rows
            FROM (
                SELECT pokemon_id
                FROM clean_pokemon
                GROUP BY pokemon_id
                HAVING COUNT(*) > 1
            ) duplicates;
        ''',
    },
]


def run_quality_checks():
    results = []

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("TRUNCATE TABLE data_quality_results;")

            for check in QUALITY_CHECKS:
                cur.execute(check["query"])
                result = cur.fetchone()
                failed_rows = result["failed_rows"]
                status = "passed" if failed_rows == 0 else "failed"

                cur.execute(
                    '''
                    INSERT INTO data_quality_results (check_name, status, failed_rows)
                    VALUES (%s, %s, %s)
                    RETURNING check_id, check_name, status, failed_rows, checked_at;
                    ''',
                    (check["name"], status, failed_rows),
                )
                results.append(cur.fetchone())

        conn.commit()

    return results


def get_quality_results():
    query = '''
        SELECT check_id, check_name, status, failed_rows, checked_at
        FROM data_quality_results
        ORDER BY checked_at DESC, check_id;
    '''

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query)
            return cur.fetchall()
