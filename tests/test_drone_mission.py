"""Unit tests for Drone Mission Planning, GSD, and Photogrammetry Math.
"""

import pytest
from skybuild.drone_mission import (
    calculate_gsd,
    calculate_flight_altitude,
    calculate_footprint,
    calculate_photo_spacing,
    estimate_mission_time,
    estimate_battery_consumption,
    generate_grid_waypoints,
    export_geojson,
    CameraSensor,
    MAVIC_3_ENTERPRISE,
    PHANTOM_4_RTK,
)


class TestGSDCalculations:
    def test_gsd_mavic3(self, sample_mavic_sensor: CameraSensor):
        # At 100m altitude, GSD = (100 * 100 * 17.3) / (12.29 * 5280) ~= 2.666 cm/px
        gsd = calculate_gsd(sample_mavic_sensor, 100.0)
        assert 2.60 <= gsd <= 2.70

    def test_gsd_p4rtk(self, sample_p4_rtk_sensor: CameraSensor):
        # At 50m altitude, GSD = (50 * 100 * 13.2) / (8.8 * 5472) ~= 1.37 cm/px
        gsd = calculate_gsd(sample_p4_rtk_sensor, 50.0)
        assert 1.35 <= gsd <= 1.40

    def test_gsd_altitude_inverse(self, sample_mavic_sensor: CameraSensor):
        target_gsd = 2.0  # 2.0 cm/px
        altitude = calculate_flight_altitude(sample_mavic_sensor, target_gsd)
        calculated_gsd = calculate_gsd(sample_mavic_sensor, altitude)
        assert pytest.approx(calculated_gsd, rel=1e-2) == target_gsd

    def test_invalid_altitude_raises(self, sample_mavic_sensor: CameraSensor):
        with pytest.raises(ValueError, match="greater than zero"):
            calculate_gsd(sample_mavic_sensor, -10.0)


class TestFootprintAndSpacing:
    def test_calculate_footprint(self, sample_mavic_sensor: CameraSensor):
        # At 60m altitude: width = (60 * 17.3) / 12.29 ~= 84.46m; height = (60 * 13.0) / 12.29 ~= 63.47m
        width, height = calculate_footprint(sample_mavic_sensor, 60.0)
        assert 84.0 <= width <= 85.0
        assert 63.0 <= height <= 64.0

    def test_calculate_photo_spacing(self):
        footprint = (100.0, 80.0)
        # 75% forward overlap -> 80 * 0.25 = 20m interval
        # 60% side overlap -> 100 * 0.40 = 40m spacing
        trigger_m, line_m = calculate_photo_spacing(footprint, forward_overlap=0.75, side_overlap=0.60)
        assert trigger_m == 20.0
        assert line_m == 40.0

    def test_invalid_overlap_raises(self):
        with pytest.raises(ValueError):
            calculate_photo_spacing((100.0, 80.0), forward_overlap=1.5)


class TestMissionTimeAndBattery:
    def test_estimate_mission_time(self):
        # 4800m at 8m/s = 600s = 10 min. 10 turns * 3s = 30s. Total = 630s = 10.5 min.
        time_min = estimate_mission_time(4800.0, flight_speed_m_s=8.0, turn_count=10, turn_delay_s=3.0)
        assert time_min == 10.5

    def test_estimate_battery_consumption_safe(self):
        result = estimate_battery_consumption(flight_time_min=15.0)
        assert result["is_within_safety_margin"] is True
        assert result["remaining_percent"] > 25.0

    def test_estimate_battery_consumption_exceeded(self):
        result = estimate_battery_consumption(flight_time_min=30.0)
        assert result["is_within_safety_margin"] is False
        assert result["remaining_percent"] < 25.0


class TestGridWaypointsAndGeoJSON:
    def test_generate_grid_waypoints(self):
        min_lat, max_lat = 51.500, 51.505
        min_lon, max_lon = -0.120, -0.115
        waypoints = generate_grid_waypoints(min_lat, min_lon, max_lat, max_lon, altitude_m=60.0, line_spacing_m=30.0)
        assert len(waypoints) >= 4
        assert waypoints[0]["altitude_m"] == 60.0
        assert waypoints[0]["lat"] == 51.500

    def test_export_geojson(self):
        waypoints = [
            {"index": 1, "lat": 51.500, "lon": -0.120, "altitude_m": 60.0},
            {"index": 2, "lat": 51.500, "lon": -0.115, "altitude_m": 60.0},
        ]
        doc = export_geojson(waypoints)
        assert doc["type"] == "FeatureCollection"
        assert len(doc["features"]) == 3  # 1 LineString + 2 Points
