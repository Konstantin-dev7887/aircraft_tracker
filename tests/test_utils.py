from src.aircraft import Aircraft
from src.utils import (
    filter_aircraft_by_country,
    filter_aircraft_by_altitude_range,
    sort_aircraft_by_altitude,
    get_top_n_aircraft,
    print_aircraft_list
)

def test_filter_by_country():
    ac1 = Aircraft("abc123", "C1", "Russia", None, None, 0, 0, False)
    ac2 = Aircraft("def456", "C2", "USA", None, None, 0, 0, False)
    ac3 = Aircraft("ghi789", "C3", "Russia", None, None, 0, 0, False)
    lst = [ac1, ac2, ac3]
    filtered = filter_aircraft_by_country(lst, ["Russia"])
    assert len(filtered) == 2
    assert filtered[0].origin_country == "Russia"

def test_filter_by_altitude_range():
    ac1 = Aircraft("abc123", "C1", "RUS", None, 5000, 0, 0, False)
    ac2 = Aircraft("def456", "C2", "RUS", None, 12000, 0, 0, False)
    ac3 = Aircraft("ghi789", "C3", "RUS", None, None, 0, 0, False)
    lst = [ac1, ac2, ac3]
    filtered = filter_aircraft_by_altitude_range(lst, 4000, 10000)
    assert len(filtered) == 1
    assert filtered[0].altitude == 5000

def test_sort_aircraft_by_altitude():
    ac1 = Aircraft("abc123", "C1", "RUS", None, 5000, 0, 0, False)
    ac2 = Aircraft("def456", "C2", "RUS", None, 12000, 0, 0, False)
    ac3 = Aircraft("ghi789", "C3", "RUS", None, None, 0, 0, False)
    lst = [ac1, ac2, ac3]
    sorted_asc = sort_aircraft_by_altitude(lst, reverse=False)
    # Проверяем, что числовые высоты идут по возрастанию
    altitudes = [a.altitude for a in sorted_asc if a.altitude is not None]
    assert altitudes == sorted(altitudes)
    # Проверяем, что все три самолёта остались в списке
    assert len(sorted_asc) == 3


def test_get_top_n():
    ac1 = Aircraft("abc123", "C1", "RUS", None, 10000, 0, 0, False)
    ac2 = Aircraft("def456", "C2", "RUS", None, 12000, 0, 0, False)
    lst = [ac1, ac2]
    top = get_top_n_aircraft(lst, 1)
    assert len(top) == 1

def test_print_aircraft_list_empty(capsys):
    print_aircraft_list([])
    captured = capsys.readouterr()
    assert "Нет данных для отображения" in captured.out

def test_print_aircraft_list_nonempty(capsys):
    ac = Aircraft("abc123", "AFL", "Russia", 250.0, 10000.0, 0, 0, False)
    print_aircraft_list([ac])
    captured = capsys.readouterr()
    assert "abc123" in captured.out
