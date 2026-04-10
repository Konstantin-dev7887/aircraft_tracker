from typing import List
from src.opensky_api import OpenSkyAPI
from src.aircraft import Aircraft
from src.json_saver import JSONSaver
from src.utils import (
    filter_aircraft_by_country,
    filter_aircraft_by_altitude_range,
    sort_aircraft_by_altitude,
    get_top_n_aircraft,
    print_aircraft_list
)

def user_interaction() -> None:
    """
    Функция взаимодействия с пользователем через консоль.
    """
    api = OpenSkyAPI()
    json_saver = JSONSaver()
    current_aircrafts = []

    while True:
        print("\n=== Трекер самолётов ===")
        print("1. Получить данные о самолётах по стране")
        print("2. Показать топ N самолётов по высоте (из последнего запроса)")
        print("3. Фильтровать по стране регистрации")
        print("4. Сохранить текущий список в JSON")
        print("5. Загрузить данные из JSON")
        print("6. Выход")
        choice = input("Выберите действие (1-6): ").strip()

        if choice == "1":
            country = input("Введите название страны (на английском): ").strip()
            try:
                print("Запрос данных...")
                data = api.get_aircraft_data(country)
                current_aircrafts = Aircraft.cast_to_object_list(data)
                print(f"Получено самолётов: {len(current_aircrafts)}")
                for ac in current_aircrafts:
                    json_saver.add_aircraft(ac.to_dict())
                print_aircraft_list(current_aircrafts[:10])  # покажем первые 10
            except Exception as e:
                print(f"Ошибка: {e}")

        elif choice == "2":
            if not current_aircrafts:
                print("Сначала получите данные (пункт 1).")
                continue
            try:
                n = int(input("Сколько самолётов показать в топе? "))
                sorted_aircrafts = sort_aircraft_by_altitude(current_aircrafts, reverse=True)
                top_n = get_top_n_aircraft(sorted_aircrafts, n)
                print_aircraft_list(top_n)
            except ValueError:
                print("Введите целое число.")

        elif choice == "3":
            if not current_aircrafts:
                print("Сначала получите данные (пункт 1).")
                continue
            countries_input = input("Введите страны регистрации через запятую (например United States,Russia): ").strip()
            countries = [c.strip() for c in countries_input.split(",") if c.strip()]
            filtered = filter_aircraft_by_country(current_aircrafts, countries)
            print(f"Найдено самолётов: {len(filtered)}")
            print_aircraft_list(filtered)

        elif choice == "4":
            if not current_aircrafts:
                print("Нет данных для сохранения.")
                continue
            for ac in current_aircrafts:
                json_saver.add_aircraft(ac.to_dict())
            print("Данные сохранены в JSON.")

        elif choice == "5":
            criteria_input = input("Введите критерии фильтра в формате ключ=значение через запятую (или Enter для всех): ").strip()
            criteria = {}
            if criteria_input:
                for pair in criteria_input.split(","):
                    if "=" in pair:
                        k, v = pair.split("=", 1)
                        criteria[k.strip()] = v.strip()
            data = json_saver.get_aircrafts(criteria if criteria else None)
            current_aircrafts = Aircraft.cast_to_object_list(data)
            print(f"Загружено самолётов: {len(current_aircrafts)}")
            print_aircraft_list(current_aircrafts)

        elif choice == "6":
            print("До свидания!")
            break
        else:
            print("Неверный ввод, попробуйте снова.")

if __name__ == "__main__":
    user_interaction()
