import time
from typing import Any

import requests


class NominatimAPI:
    """Класс для получения географических границ (bounding box) стран через Nominatim API."""

    BASE_URL = "https://nominatim." + "openstreetmap.org/search"

    def get_country_bbox(self, country_name: str) -> dict[str, Any] | None:
        """Возвращает координаты границ страны (lamin, lamax, lomin, lomax)."""
        headers = {"User-Agent": "OpenSkyAeroplanesStudentProject/1.0"}
        params: dict[str, str | int] = {
            "q": country_name,
            "format": "json",
            "limit": 1,
        }
        response = requests.get(self.BASE_URL, params=params, headers=headers, timeout=15)
        response.raise_for_status()
        data = response.json()

        if not data:
            return None

        bbox = data[0]["boundingbox"]  # [min_lat, max_lat, min_lon, max_lon]
        time.sleep(1.1)  # Соблюдение лимита Nominatim (не более 1 запроса в секунду)

        return {
            "country_name": country_name,
            "lamin": float(bbox[0]),
            "lamax": float(bbox[1]),
            "lomin": float(bbox[2]),
            "lomax": float(bbox[3]),
        }


class OpenSkyAPI:
    """Класс для получения данных о самолетах в воздушном пространстве через OpenSky API."""

    BASE_URL = "https://opensky-network.org" + "/api/states/all"

    def get_aeroplanes_in_bbox(self, bbox: dict[str, Any]) -> list[dict[str, Any]]:
        """Возвращает список словарей с данными о самолетах в заданных координатах."""
        params = {
            "lamin": bbox["lamin"],
            "lamax": bbox["lamax"],
            "lomin": bbox["lomin"],
            "lomax": bbox["lomax"],
        }
        response = requests.get(self.BASE_URL, params=params, timeout=20)
        response.raise_for_status()
        states = response.json().get("states") or []

        aeroplanes: list[dict[str, Any]] = []
        for state in states:
            # state[8] (on_ground) == False означает, что самолет находится в воздухе
            if state[8] is False:
                aeroplanes.append(
                    {
                        "icao24": state[0],
                        "callsign": state[1].strip() if state[1] else None,
                        "origin_country": state[2],
                        "longitude": state[5],
                        "latitude": state[6],
                        "baro_altitude": state[7],
                        "velocity": state[9],
                    }
                )
        return aeroplanes
