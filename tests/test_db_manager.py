from unittest.mock import MagicMock, patch

import pytest

from src.db_manager import DBManager


@pytest.fixture
def db_manager() -> DBManager:
    """Фикстура с тестовыми параметрами подключения."""
    return DBManager({"host": "localhost", "dbname": "test_db", "user": "postgres", "password": "123"})


@patch("src.db_manager.psycopg2.connect")
def test_get_countries_and_aeroplanes_count(mock_connect: MagicMock, db_manager: DBManager) -> None:
    """Проверяет получение списка стран и количества самолетов."""
    mock_cursor = MagicMock()
    mock_cursor.fetchall.return_value = [("France", 500), ("Germany", 300)]
    mock_connect.return_value.__enter__.return_value.cursor.return_value.__enter__.return_value = mock_cursor

    result = db_manager.get_countries_and_aeroplanes_count()
    assert result == [("France", 500), ("Germany", 300)]


@patch("src.db_manager.psycopg2.connect")
def test_get_avg_speed(mock_connect: MagicMock, db_manager: DBManager) -> None:
    """Проверяет расчет и округление средней скорости."""
    mock_cursor = MagicMock()
    mock_cursor.fetchall.return_value = [(174.1145,)]
    mock_connect.return_value.__enter__.return_value.cursor.return_value.__enter__.return_value = mock_cursor

    assert db_manager.get_avg_speed() == 174.11


@patch("src.db_manager.psycopg2.connect")
def test_get_avg_speed_empty(mock_connect: MagicMock, db_manager: DBManager) -> None:
    """Проверяет возврат 0.0, если данных о скорости нет."""
    mock_cursor = MagicMock()
    mock_cursor.fetchall.return_value = [(None,)]
    mock_connect.return_value.__enter__.return_value.cursor.return_value.__enter__.return_value = mock_cursor

    assert db_manager.get_avg_speed() == 0.0


@patch("src.db_manager.psycopg2.connect")
def test_get_aeroplanes_with_keyword(mock_connect: MagicMock, db_manager: DBManager) -> None:
    """Проверяет поиск самолетов по ключевому слову в позывном."""
    mock_cursor = MagicMock()
    mock_cursor.fetchall.return_value = [("3c6662", "DLH233", "Germany", 153.37)]
    mock_connect.return_value.__enter__.return_value.cursor.return_value.__enter__.return_value = mock_cursor

    result = db_manager.get_aeroplanes_with_keyword("DLH")
    assert result == [("3c6662", "DLH233", "Germany", 153.37)]
    mock_cursor.execute.assert_called_once()
