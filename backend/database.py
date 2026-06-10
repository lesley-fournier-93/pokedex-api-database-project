from pathlib import Path

import psycopg2
from psycopg2.extras import RealDictCursor

from backend.config import DB_HOST, DB_PORT, DB_NAME, DB_USER, DB_PASSWORD


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def get_connection():
    return psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        cursor_factory=RealDictCursor,
    )


def execute_sql_file(file_path: str):
    sql_path = PROJECT_ROOT / file_path

    if not sql_path.exists():
        raise FileNotFoundError(f"SQL file not found: {sql_path}")

    with open(sql_path, "r", encoding="utf-8") as file:
        sql = file.read()

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql)
        conn.commit()
