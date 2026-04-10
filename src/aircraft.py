from typing import Optional, List, Dict, Any

class Aircraft:
    """
    Класс, представляющий воздушное судно.
    Атрибуты:
        icao24: уникальный идентификатор
        callsign: позывной
        origin_country: страна регистрации
        velocity: скорость (м/с)
        altitude: высота (м)
        longitude: долгота
        latitude: широта
        on_ground: на земле?
    """
    __slots__ = ("icao24", "callsign", "origin_country", "velocity",
                 "altitude", "longitude", "latitude", "on_ground")

    def __init__(self, icao24: str, callsign: Optional[str], origin_country: str,
                 velocity: Optional[float], altitude: Optional[float],
                 longitude: Optional[float], latitude: Optional[float],
                 on_ground: bool):
        self.icao24 = self.__validate_icao24(icao24)
        self.callsign = self.__validate_callsign(callsign)
        self.origin_country = self.__validate_country(origin_country)
        self.velocity = self.__validate_velocity(velocity)
        self.altitude = self.__validate_altitude(altitude)
        self.longitude = self.__validate_longitude(longitude)
        self.latitude = self.__validate_latitude(latitude)
        self.on_ground = self.__validate_on_ground(on_ground)

    # Приватные методы валидации
    @staticmethod
    def __validate_icao24(value: str) -> str:
        if not isinstance(value, str) or len(value) != 6:
            raise ValueError("ICAO24 должен быть строкой из 6 символов")
        return value

    @staticmethod
    def __validate_callsign(value: Optional[str]) -> Optional[str]:
        if value is not None and (not isinstance(value, str) or value == ""):
            return None
        return value

    @staticmethod
    def __validate_country(value: str) -> str:
        if not isinstance(value, str) or value == "":
            raise ValueError("Страна регистрации должна быть непустой строкой")
        return value

    @staticmethod
    def __validate_velocity(value: Optional[float]) -> Optional[float]:
        if value is not None:
            if not isinstance(value, (int, float)):
                raise ValueError("Скорость должна быть числом")
            if value < 0:
                raise ValueError("Скорость не может быть отрицательной")
        return value

    @staticmethod
    def __validate_altitude(value: Optional[float]) -> Optional[float]:
        if value is not None:
            if not isinstance(value, (int, float)):
                raise ValueError("Высота должна быть числом")
        return value

    @staticmethod
    def __validate_longitude(value: Optional[float]) -> Optional[float]:
        if value is not None:
            if not isinstance(value, (int, float)):
                raise ValueError("Долгота должна быть числом")
            if not -180 <= value <= 180:
                raise ValueError("Долгота должна быть в диапазоне [-180, 180]")
        return value

    @staticmethod
    def __validate_latitude(value: Optional[float]) -> Optional[float]:
        if value is not None:
            if not isinstance(value, (int, float)):
                raise ValueError("Широта должна быть числом")
            if not -90 <= value <= 90:
                raise ValueError("Широта должна быть в диапазоне [-90, 90]")
        return value

    @staticmethod
    def __validate_on_ground(value: bool) -> bool:
        if not isinstance(value, bool):
            raise ValueError("on_ground должно быть булевым значением")
        return value

    # Магические методы сравнения по высоте
    def __lt__(self, other: 'Aircraft') -> bool:
        if not isinstance(other, Aircraft):
            return NotImplemented
        return (self.altitude or -float('inf')) < (other.altitude or -float('inf'))

    def __le__(self, other: 'Aircraft') -> bool:
        if not isinstance(other, Aircraft):
            return NotImplemented
        return (self.altitude or -float('inf')) <= (other.altitude or -float('inf'))

    def __eq__(self, other: 'Aircraft') -> bool:
        if not isinstance(other, Aircraft):
            return NotImplemented
        return (self.altitude or -float('inf')) == (other.altitude or -float('inf'))

    def __gt__(self, other: 'Aircraft') -> bool:
        if not isinstance(other, Aircraft):
            return NotImplemented
        return (self.altitude or -float('inf')) > (other.altitude or -float('inf'))

    def __ge__(self, other: 'Aircraft') -> bool:
        if not isinstance(other, Aircraft):
            return NotImplemented
        return (self.altitude or -float('inf')) >= (other.altitude or -float('inf'))

    # Метод для преобразования списка словарей в список объектов
    @classmethod
    def cast_to_object_list(cls, data: List[Dict[str, Any]]) -> List['Aircraft']:
        """
        Преобразует список словарей (из API) в список объектов Aircraft.
        """
        aircraft_list = []
        for item in data:
            try:
                aircraft = cls(
                    icao24=item["icao24"],
                    callsign=item.get("callsign"),
                    origin_country=item["origin_country"],
                    velocity=item.get("velocity"),
                    altitude=item.get("altitude"),
                    longitude=item.get("longitude"),
                    latitude=item.get("latitude"),
                    on_ground=bool(item.get("on_ground", False))
                )
                aircraft_list.append(aircraft)
            except ValueError:
                continue  # Пропускаем некорректные записи
        return aircraft_list

    def to_dict(self) -> Dict[str, Any]:
        """Сериализация в словарь для сохранения."""
        return {
            "icao24": self.icao24,
            "callsign": self.callsign,
            "origin_country": self.origin_country,
            "velocity": self.velocity,
            "altitude": self.altitude,
            "longitude": self.longitude,
            "latitude": self.latitude,
            "on_ground": self.on_ground
        }
