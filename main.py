from src.api import NominatimAPI, OpenSkyAPI
from src.config import get_db_config
from src.db_manager import DBManager
from src.db_setup import clear_tables, create_tables, insert_country_and_aeroplanes


def main() -> None:
    """Основной сценарий загрузки данных и демонстрации работы DBManager."""
    db_params = get_db_config()
    countries = ["Germany", "France", "Italy", "Spain", "Switzerland"]

    print("1. Создание и очистка таблиц в PostgreSQL...")
    create_tables(db_params)
    clear_tables(db_params)

    nominatim = NominatimAPI()
    opensky = OpenSkyAPI()

    print("2. Сбор данных из Nominatim и OpenSky...")
    for country in countries:
        bbox = nominatim.get_country_bbox(country)
        if not bbox:
            print(f"   Не удалось найти координаты для {country}")
            continue

        aeroplanes = opensky.get_aeroplanes_in_bbox(bbox)
        insert_country_and_aeroplanes(db_params, bbox, aeroplanes)
        print(f"   {country}: загружено {len(aeroplanes)} самолетов в воздухе.")

    db_manager = DBManager(db_params)

    print("\n--- Количество самолетов по странам ---")
    for country_name, count in db_manager.get_countries_and_aeroplanes_count():
        print(f"{country_name}: {count}")

    all_planes = db_manager.get_all_aeroplanes()
    print(f"\n--- Всего самолетов в БД: {len(all_planes)} (первые 5) ---")
    for plane in all_planes[:5]:
        print(plane)

    avg_speed = db_manager.get_avg_speed()
    print(f"\n--- Средняя скорость самолетов: {avg_speed} м/с ---")

    faster_planes = db_manager.get_aeroplanes_with_higher_speed()
    print(f"\n--- Самолеты со скоростью выше средней: {len(faster_planes)} (первые 5) ---")
    for plane in faster_planes[:5]:
        print(plane)

    keyword = "DLH"  # Lufthansa (часто летает над Европой)
    matched_planes = db_manager.get_aeroplanes_with_keyword(keyword)
    print(f"\n--- Самолеты с позывным '{keyword}': {len(matched_planes)} ---")
    for plane in matched_planes[:5]:
        print(plane)


if __name__ == "__main__":
    main()
