import os
import pytest
from src.json_saver import JSONSaver

@pytest.fixture
def json_saver(tmp_path):
    filename = tmp_path / "test_aircraft.json"
    return JSONSaver(str(filename))

def test_add_aircraft(json_saver):
    ac_data = {"icao24": "abc123", "callsign": "TEST", "origin_country": "Russia"}
    json_saver.add_aircraft(ac_data)
    data = json_saver.get_aircrafts()
    assert len(data) == 1
    assert data[0]["icao24"] == "abc123"

def test_no_duplicate(json_saver):
    ac_data = {"icao24": "abc123", "callsign": "TEST", "origin_country": "Russia"}
    json_saver.add_aircraft(ac_data)
    json_saver.add_aircraft(ac_data)
    data = json_saver.get_aircrafts()
    assert len(data) == 1

def test_get_by_criteria(json_saver):
    ac1 = {"icao24": "abc123", "origin_country": "Russia"}
    ac2 = {"icao24": "def456", "origin_country": "USA"}
    json_saver.add_aircraft(ac1)
    json_saver.add_aircraft(ac2)
    result = json_saver.get_aircrafts({"origin_country": "USA"})
    assert len(result) == 1
    assert result[0]["icao24"] == "def456"

def test_delete_aircraft(json_saver):
    ac1 = {"icao24": "abc123", "origin_country": "Russia"}
    ac2 = {"icao24": "def456", "origin_country": "USA"}
    json_saver.add_aircraft(ac1)
    json_saver.add_aircraft(ac2)
    json_saver.delete_aircraft({"origin_country": "Russia"})
    data = json_saver.get_aircrafts()
    assert len(data) == 1
    assert data[0]["icao24"] == "def456"
