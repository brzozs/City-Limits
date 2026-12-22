import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from traffic_data import TRAFFIC_DATA, get_current_volume, get_spawn_interval


def test_profiles_cover_a_full_day():
    assert len(TRAFFIC_DATA) == 3
    for values in TRAFFIC_DATA.values():
        assert len(values) == 24
        assert all(value > 0 for value in values)


def test_hourly_profile_interpolates_and_wraps():
    city = "New York City"
    values = TRAFFIC_DATA[city]
    assert get_current_volume(city, 7, 24) == values[7]
    assert get_current_volume(city, 7.5, 24) == int((values[7] + values[8]) / 2)
    assert get_current_volume(city, 23.5, 24) == int((values[23] + values[0]) / 2)
    assert get_current_volume(city, 24, 24) == values[0]


def test_rush_hour_and_level_change_spawn_rate():
    for city in TRAFFIC_DATA:
        assert get_spawn_interval(city, 17, 24, 1) < get_spawn_interval(city, 3, 24, 1)
        assert get_spawn_interval(city, 17, 24, 3) < get_spawn_interval(city, 17, 24, 1)


def test_invalid_clock_has_safe_fallback():
    assert get_current_volume("Chicago", 0, 0) == 0
    assert get_spawn_interval("Chicago", 0, 0) > 0
