from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional

class BaseFileHandler(ABC):
    """
    Абстрактный класс для сохранения/загрузки данных о самолётах.
    """

    @abstractmethod
    def add_aircraft(self, aircraft_data: Dict[str, Any]) -> None:
        """Добавить информацию об одном самолёте в файл."""
        pass

    @abstractmethod
    def get_aircrafts(self, criteria: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        """Получить список самолётов, соответствующих критериям."""
        pass

    @abstractmethod
    def delete_aircraft(self, criteria: Dict[str, Any]) -> None:
        """Удалить самолёты по критериям."""
        pass
