import pytest
from unittest.mock import patch, Mock
from src.opensky_api import OpenSkyAPI

def test_get_country_bbox_success():
    api = OpenSkyAPI()
    mock_response = Mock()
    mock_response.json.return_value = [{"boundingbox": ["10.0", "20.0", "30.0", "40.0"]}]
    mock_response.raise_for_status = Mock()
    with patch("requests.get", return_value=mock_response):
        bbox = api._get_country_bbox("Test")
        assert bbox == (10.0, 20.0, 30.0, 40.0)

#def test_get_country_bbox_failure():
#    api = OpenSkyAPI()
#    with patch("requests.get", side_effect=Exception):
#        bbox = api._get_country_bbox("Test")
#        assert bbox is None

def test_get_aircraft_data():
    api = OpenSkyAPI()
    with patch.object(api, '_connect', return_value=True), \
         patch.object(api, '_get_country_bbox', return_value=(1,2,3,4)), \
         patch("requests.get") as mock_get:
        mock_response = Mock()
        mock_response.json.return_value = {
            "states": [
                ["icao1", "CALL1", "USA", 123, 456, 10.0, 20.0, 1000, False, 200, 0, 0, None, 1100, None, False, 0]
            ]
        }
        mock_response.raise_for_status = Mock()
        mock_get.return_value = mock_response

        data = api.get_aircraft_data("USA")
        assert len(data) == 1
        assert data[0]["icao24"] == "icao1"


