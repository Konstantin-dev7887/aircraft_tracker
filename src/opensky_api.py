import requests
from typing import List, Dict, Any, Optional, Tuple
from src.api import BaseAPI

class OpenSkyAPI(BaseAPI):
    """
    Класс для работы с API Nominatim (координаты) и OpenSky Network (самолёты).
    Наследуется от BaseAPI.
    """

    def __init__(self):
        self.__base_url_nominatim = "https://nominatim.openstreetmap.org/search"
        self.__base_url_opensky = "https://opensky-network.org/api/states/all"
        self.__headers = {"User-Agent": "AircraftTracker/1.0 (k58388593@gmail.com.com)"}

    def _connect(self) -> bool:
        """
        Проверяет доступность API OpenSky (возвращает True, если статус 200).
        :return: True если сервер доступен.
        """
        try:
            response = requests.get(self.__base_url_opensky, timeout=5)
            return response.status_code == 200
        except requests.RequestException:
            return False

    def _get_country_bbox(self, country: str) -> Optional[Tuple[float, float, float, float]]:
        """
        Получает bounding box страны через Nominatim.
        :param country: Название страны.
        :return: Кортеж (min_lat, max_lat, min_lon, max_lon) или None.
        """
        params = {
            "q": country,
            "format": "json",
            "limit": 1
        }
        try:
            response = requests.get(
                self.__base_url_nominatim,
                params=params,
                headers=self.__headers,
                timeout=10
            )
            response.raise_for_status()
            data = response.json()
            if data:
                bbox = data[0]["boundingbox"]
                # bbox: [south, north, west, east] (строки)
                south = float(bbox[0])
                north = float(bbox[1])
                west = float(bbox[2])
                east = float(bbox[3])
                return (south, north, west, east)
            return None
        except (requests.RequestException, KeyError, ValueError, IndexError):
            return None

    def get_aircraft_data(self, country: str) -> List[Dict[str, Any]]:
        """
        Получает список самолётов в пределах страны.
        :param country: Название страны.
        :return: Список словарей с данными о самолётах.
        """
        if not self._connect():
            raise ConnectionError("Не удалось подключиться к OpenSky API.")

        bbox = self._get_country_bbox(country)
        if not bbox:
            raise ValueError(f"Не удалось определить границы страны: {country}")

        south, north, west, east = bbox
        params = {
            "lamin": south,
            "lamax": north,
            "lomin": west,
            "lomax": east
        }

        response = requests.get(self.__base_url_opensky, params=params, timeout=15)
        response.raise_for_status()
        data = response.json()

        states = data.get("states", [])
        aircraft_list = []
        for state in states:
            # state: [icao24, callsign, origin_country, time_position, last_contact,
            #         longitude, latitude, baro_altitude, on_ground, velocity,
            #         true_track, vertical_rate, sensors, geo_altitude, squawk, spi, position_source]
            if state[5] is not None and state[6] is not None:  # координаты есть
                aircraft_list.append({
                    "icao24": state[0],
                    "callsign": state[1].strip() if state[1] else None,
                    "origin_country": state[2],
                    "longitude": state[5],
                    "latitude": state[6],
                    "altitude": state[7],          # барометрическая высота (м)
                    "on_ground": state[8],
                    "velocity": state[9],           # скорость (м/с)
                    "true_track": state[10],
                    "vertical_rate": state[11],
                    "geo_altitude": state[13]       # геоидная высота (м)
                })
        return aircraft_list
