import os
from typing import Any

from dotenv import load_dotenv

load_dotenv()


def get_db_config() -> dict[str, Any]:
    """Возвращает параметры подключения к PostgreSQL из .env."""
    return {
        "host": os.getenv("DB_HOST", "localhost"),
        "dbname": os.getenv("DB_NAME", "opensky_db"),
        "user": os.getenv("DB_USER", "postgres"),
        "password": os.getenv("DB_PASSWORD", ""),
        "port": os.getenv("DB_PORT", "5432"),
    }
