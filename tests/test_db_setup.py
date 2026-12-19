from unittest.mock import MagicMock, patch

from src.db_setup import clear_tables, create_tables, insert_country_and_aeroplanes

DB_PARAMS = {"host": "localhost", "dbname": "test_db", "user": "postgres", "password": "123"}


@patch("src.db_setup.psycopg2.connect")
def test_create_tables(mock_connect: MagicMock) -> None:
    """Проверяет вызов SQL-запросов создания таблиц countries и aeroplanes."""
    mock_cursor = MagicMock()
    mock_connect.return_value.__enter__.return_value.cursor.return_value.__enter__.return_value = mock_cursor

    create_tables(DB_PARAMS)
    assert mock_cursor.execute.call_count == 2


@patch("src.db_setup.psycopg2.connect")
def test_clear_tables(mock_connect: MagicMock) -> None:
    """Проверяет очистку таблиц перед загрузкой новых данных."""
    mock_cursor = MagicMock()
    mock_connect.return_value.__enter__.return_value.cursor.return_value.__enter__.return_value = mock_cursor

    clear_tables(DB_PARAMS)
    mock_cursor.execute.assert_called_once()


@patch("src.db_setup.psycopg2.connect")
def test_insert_country_and_aeroplanes(mock_connect: MagicMock) -> None:
    """Проверяет сохранение страны и её самолетов в БД."""
    mock_cursor = MagicMock()
    mock_cursor.fetchone.return_value = (1,)
    mock_connect.return_value.__enter__.return_value.cursor.return_value.__enter__.return_value = mock_cursor

    country = {"country_name": "Germany", "lamin": 47.0, "lamax": 55.0, "lomin": 5.0, "lomax": 15.0}
    planes = [
        {
            "icao24": "3c6662",
            "callsign": "DLH233",
            "origin_country": "Germany",
            "longitude": 10.5,
            "latitude": 50.1,
            "baro_altitude": 9000.0,
            "velocity": 210.5,
        }
    ]

    insert_country_and_aeroplanes(DB_PARAMS, country, planes)
    assert mock_cursor.execute.call_count == 2
