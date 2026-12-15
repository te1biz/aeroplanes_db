from typing import Any

import psycopg2


def create_tables(db_params: dict[str, str]) -> None:
    """Создает таблицы countries и aeroplanes в PostgreSQL."""
    with psycopg2.connect(**db_params) as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS countries (
                    country_id SERIAL PRIMARY KEY,
                    country_name VARCHAR(100) UNIQUE NOT NULL,
                    lamin FLOAT NOT NULL,
                    lamax FLOAT NOT NULL,
                    lomin FLOAT NOT NULL,
                    lomax FLOAT NOT NULL
                );
                """
            )
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS aeroplanes (
                    aeroplane_id SERIAL PRIMARY KEY,
                    icao24 VARCHAR(20) NOT NULL,
                    callsign VARCHAR(20),
                    origin_country VARCHAR(100),
                    longitude FLOAT,
                    latitude FLOAT,
                    baro_altitude FLOAT,
                    velocity FLOAT,
                    country_id INT REFERENCES countries(country_id) ON DELETE CASCADE
                );
                """
            )
        conn.commit()


def clear_tables(db_params: dict[str, str]) -> None:
    """Очищает таблицы перед повторной загрузкой актуальных данных."""
    with psycopg2.connect(**db_params) as conn:
        with conn.cursor() as cur:
            cur.execute("TRUNCATE TABLE aeroplanes, countries RESTART IDENTITY CASCADE;")
        conn.commit()


def insert_country_and_aeroplanes(
    db_params: dict[str, str],
    country_data: dict[str, Any],
    aeroplanes_data: list[dict[str, Any]],
) -> None:
    """Сохраняет страну и список её самолетов в базу данных."""
    with psycopg2.connect(**db_params) as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO countries (country_name, lamin, lamax, lomin, lomax)
                VALUES (%s, %s, %s, %s, %s)
                RETURNING country_id;
                """,
                (
                    country_data["country_name"],
                    country_data["lamin"],
                    country_data["lamax"],
                    country_data["lomin"],
                    country_data["lomax"],
                ),
            )
            row = cur.fetchone()
            if not row:
                return
            country_id = row[0]

            for plane in aeroplanes_data:
                cur.execute(
                    """
                    INSERT INTO aeroplanes (
                        icao24, callsign, origin_country, longitude, latitude, baro_altitude, velocity, country_id
                    )
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s);
                    """,
                    (
                        plane["icao24"],
                        plane["callsign"],
                        plane["origin_country"],
                        plane["longitude"],
                        plane["latitude"],
                        plane["baro_altitude"],
                        plane["velocity"],
                        country_id,
                    ),
                )
        conn.commit()
