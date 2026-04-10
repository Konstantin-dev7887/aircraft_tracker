from typing import List
from src.aircraft import Aircraft

def filter_aircraft_by_country(aircraft_list: List[Aircraft], countries: List[str]) -> List[Aircraft]:
    """
    Фильтрует список самолётов по стране регистрации.
    :param aircraft_list: список объектов Aircraft
    :param countries: список названий стран (регистрозависимо)
    :return: отфильтрованный список
    """
    if not countries:
        return aircraft_list
    return [a for a in aircraft_list if a.origin_country in countries]

def filter_aircraft_by_altitude_range(aircraft_list: List[Aircraft], min_alt: float, max_alt: float) -> List[Aircraft]:
    """
    Фильтрует самолёты по диапазону высот.
    Самолёты с altitude=None исключаются.
    """
    return [a for a in aircraft_list if a.altitude is not None and min_alt <= a.altitude <= max_alt]

def sort_aircraft_by_altitude(aircraft_list: List[Aircraft], reverse: bool = True) -> List[Aircraft]:
    """
    Сортирует список самолётов по высоте.
    :param reverse: True - по убыванию (топ самых высоких)
    """
    return sorted(aircraft_list, key=lambda a: a.altitude if a.altitude is not None else -float('inf'), reverse=reverse)

def get_top_n_aircraft(aircraft_list: List[Aircraft], n: int) -> List[Aircraft]:
    """Возвращает первые n самолётов из списка."""
    return aircraft_list[:n]

def print_aircraft_list(aircraft_list: List[Aircraft]) -> None:
    """Красивый вывод информации о самолётах в консоль."""
    if not aircraft_list:
        print("Нет данных для отображения.")
        return
    print(f"{'ICAO24':<8} {'Позывной':<10} {'Страна':<20} {'Скорость (м/с)':<15} {'Высота (м)':<12} {'На земле':<8}")
    print("-" * 80)
    for a in aircraft_list:
        print(f"{a.icao24:<8} {a.callsign or 'N/A':<10} {a.origin_country:<20} "
              f"{a.velocity if a.velocity is not None else 'N/A':<15} "
              f"{a.altitude if a.altitude is not None else 'N/A':<12} "
              f"{'Да' if a.on_ground else 'Нет':<8}")
