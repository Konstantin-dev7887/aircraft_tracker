import pytest
from src.aircraft import Aircraft

def test_aircraft_creation_valid():
    ac = Aircraft("abc123", "AFL123", "Russia", 250.0, 10000.0, 37.6, 55.7, False)
    assert ac.icao24 == "abc123"
    assert ac.callsign == "AFL123"
    assert ac.origin_country == "Russia"
    assert ac.velocity == 250.0
    assert ac.altitude == 10000.0

def test_aircraft_invalid_icao24():
    with pytest.raises(ValueError):
        Aircraft("123", "CALL", "USA", None, None, None, None, False)

def test_aircraft_comparison_by_altitude():
    ac1 = Aircraft("abc123", "AFL1", "RUS", None, 10000, 0, 0, False)
    ac2 = Aircraft("def456", "AFL2", "RUS", None, 5000, 0, 0, False)
    ac3 = Aircraft("ghi789", "AFL3", "RUS", None, None, 0, 0, False)
    assert ac1 > ac2
    assert ac2 < ac1
    assert ac3 < ac1

def test_cast_to_object_list():
    data = [
        {"icao24": "abc123", "callsign": "AFL1", "origin_country": "Russia",
         "velocity": 200, "altitude": 10000, "longitude": 37.6, "latitude": 55.7, "on_ground": False},
        {"icao24": "def456", "callsign": None, "origin_country": "USA",
         "velocity": None, "altitude": None, "longitude": -122, "latitude": 47, "on_ground": True}
    ]
    aircrafts = Aircraft.cast_to_object_list(data)
    assert len(aircrafts) == 2
    assert aircrafts[0].callsign == "AFL1"
    assert aircrafts[1].callsign is None

