from abc import ABC, abstractmethod
from typing import List, Dict, Any

class BaseAPI(ABC):
    """
    Абстрактный класс для работы с API.
    Определяет общий интерфейс для получения данных о самолётах.
    """

    @abstractmethod
    def _connect(self) -> None:
        """
        Приватный метод для проверки подключения к API.
        Должен быть реализован в наследниках.
        """
        pass

    @abstractmethod
    def get_aircraft_data(self, country: str) -> List[Dict[str, Any]]:
        """
        Получение списка самолётов по названию страны.
        :param country: Название страны.
        :return: Список словарей с данными о самолётах.
        """
        pass
