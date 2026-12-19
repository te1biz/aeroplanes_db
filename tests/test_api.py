from unittest.mock import Mock, patch

from src.api import NominatimAPI, OpenSkyAPI


@patch("src.api.time.sleep")
@patch("src.api.requests.get")
def test_get_country_bbox_success(mock_get: Mock, mock_sleep: Mock) -> None:
    """Проверяет успешное получение координат границ страны из NominatimAPI."""
    mock_response = Mock()
    mock_response.json.return_value = [{"boundingbox": ["47.27", "55.05", "5.86", "15.04"]}]
    mock_get.return_value = mock_response

    api = NominatimAPI()
    result = api.get_country_bbox("Germany")

    assert result == {
        "country_name": "Germany",
        "lamin": 47.27,
        "lamax": 55.05,
        "lomin": 5.86,
        "lomax": 15.04,
    }
    mock_sleep.assert_called_once()


@patch("src.api.requests.get")
def test_get_country_bbox_empty(mock_get: Mock) -> None:
    """Проверяет возврат None, если страна не найдена."""
    mock_response = Mock()
    mock_response.json.return_value = []
    mock_get.return_value = mock_response

    api = NominatimAPI()
    assert api.get_country_bbox("UnknownCountry") is None


@patch("src.api.requests.get")
def test_get_aeroplanes_in_bbox(mock_get: Mock) -> None:
    """Проверяет фильтрацию самолетов в воздухе и очистку пробелов в позывном."""
    mock_response = Mock()
    mock_response.json.return_value = {
        "states": [
            ["3c6662", "DLH233  ", "Germany", 0, 0, 10.5, 50.1, 9000.0, False, 210.5],
            ["3c666a", "DLH5P   ", "Germany", 0, 0, 11.0, 51.0, 0.0, True, 0.0],
        ]
    }
    mock_get.return_value = mock_response

    api = OpenSkyAPI()
    bbox = {"lamin": 47.0, "lamax": 55.0, "lomin": 5.0, "lomax": 15.0}
    planes = api.get_aeroplanes_in_bbox(bbox)

    assert len(planes) == 1
    assert planes[0]["icao24"] == "3c6662"
    assert planes[0]["callsign"] == "DLH233"
    assert planes[0]["velocity"] == 210.5
