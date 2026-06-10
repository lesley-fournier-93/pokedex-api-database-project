import os
from dotenv import load_dotenv

ENV_FILE = os.getenv("ENV_FILE", ".env.development")
load_dotenv(ENV_FILE)

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = int(os.getenv("DB_PORT", "5432"))
DB_NAME = os.getenv("DB_NAME", "pokedata")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASSWORD = os.getenv("DB_PASSWORD", "postgres")

API_TITLE = "PokéData Hub API"
API_VERSION = "1.0.0"
