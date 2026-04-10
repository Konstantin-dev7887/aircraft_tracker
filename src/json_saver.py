import json
import os
from typing import List, Dict, Any, Optional
from src.file_handler import BaseFileHandler

class JSONSaver(BaseFileHandler):
    """
    Класс для работы с JSON-файлом как хранилищем данных о самолётах.
    """

    def __init__(self, filename: str = "aircraft_data.json"):
        self.__filename = filename
        # Создаём файл, если не существует
        if not os.path.exists(self.__filename):
            with open(self.__filename, 'w', encoding='utf-8') as f:
                json.dump([], f)

    def _read_data(self) -> List[Dict[str, Any]]:
        """Читает все данные из файла."""
        try:
            with open(self.__filename, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def _write_data(self, data: List[Dict[str, Any]]) -> None:
        """Записывает данные в файл."""
        with open(self.__filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

    def add_aircraft(self, aircraft_data: Dict[str, Any]) -> None:
        """
        Добавляет самолёт в файл, если его там ещё нет (проверка по icao24).
        """
        data = self._read_data()
        # Проверка на дубликат по icao24
        if not any(item.get("icao24") == aircraft_data.get("icao24") for item in data):
            data.append(aircraft_data)
            self._write_data(data)

    def get_aircrafts(self, criteria: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        """
        Возвращает список самолётов, удовлетворяющих критериям.
        Критерии: словарь {поле: значение}. Если None, возвращает все.
        """
        data = self._read_data()
        if criteria is None:
            return data
        filtered = []
        for item in data:
            match = True
            for key, value in criteria.items():
                if item.get(key) != value:
                    match = False
                    break
            if match:
                filtered.append(item)
        return filtered

    def delete_aircraft(self, criteria: Dict[str, Any]) -> None:
        """Удаляет все самолёты, соответствующие критериям."""
        data = self._read_data()
        new_data = []
        for item in data:
            match = True
            for key, value in criteria.items():
                if item.get(key) != value:
                    match = False
                    break
            if not match:
                new_data.append(item)
        self._write_data(new_data)
