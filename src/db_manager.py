from typing import Any

import psycopg2


class DBManager:
    """Класс для работы с данными о странах и самолетах в PostgreSQL."""

    def __init__(self, db_params: dict[str, Any]) -> None:
        self.db_params = db_params

    def _execute_query(self, query: str, params: tuple[Any, ...] | None = None) -> list[tuple[Any, ...]]:
        """Вспомогательный метод для выполнения SELECT-запросов."""
        with psycopg2.connect(**self.db_params) as conn:
            with conn.cursor() as cur:
                cur.execute(query, params)
                rows: list[tuple[Any, ...]] = cur.fetchall()
                return rows

    def get_countries_and_aeroplanes_count(self) -> list[tuple[str, int]]:
        """Получает список всех стран и количество самолетов в их воздушных пространствах."""
        query = """
            SELECT c.country_name, COUNT(a.aeroplane_id)
            FROM countries c
            LEFT JOIN aeroplanes a ON c.country_id = a.country_id
            GROUP BY c.country_name
            ORDER BY COUNT(a.aeroplane_id) DESC;
        """
        return self._execute_query(query)

    def get_all_aeroplanes(self) -> list[tuple[Any, ...]]:
        """Получает список всех воздушных судов."""
        query = """
            SELECT c.country_name, a.icao24, a.callsign, a.origin_country, a.velocity, a.baro_altitude
            FROM aeroplanes a
            JOIN countries c ON a.country_id = c.country_id;
        """
        return self._execute_query(query)

    def get_avg_speed(self) -> float:
        """Получает среднюю скорость по самолетам."""
        query = "SELECT AVG(velocity) FROM aeroplanes WHERE velocity IS NOT NULL;"
        result = self._execute_query(query)
        if result and result[0][0] is not None:
            return round(float(result[0][0]), 2)
        return 0.0

    def get_aeroplanes_with_higher_speed(self) -> list[tuple[Any, ...]]:
        """Получает список всех самолетов, у которых скорость выше средней."""
        query = """
            SELECT icao24, callsign, origin_country, velocity
            FROM aeroplanes
            WHERE velocity > (SELECT AVG(velocity) FROM aeroplanes WHERE velocity IS NOT NULL)
            ORDER BY velocity DESC;
        """
        return self._execute_query(query)

    def get_aeroplanes_with_keyword(self, keyword: str) -> list[tuple[Any, ...]]:
        """Получает список всех самолетов, в позывном которых содержатся переданные символы."""
        query = """
            SELECT icao24, callsign, origin_country, velocity
            FROM aeroplanes
            WHERE callsign ILIKE %s;
        """
        return self._execute_query(query, (f"%{keyword}%",))
