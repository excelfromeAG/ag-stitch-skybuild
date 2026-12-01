"""Drone Mission Planning, Photogrammetry GSD Calculations, and Flight Math for SkybuildUK.
"""

from dataclasses import dataclass
import json
import math
from typing import Dict, List, Optional, Tuple, Any


@dataclass(frozen=True)
class CameraSensor:
    name: str
    sensor_width_mm: float
    sensor_height_mm: float
    focal_length_mm: float
    image_width_px: int
    image_height_px: int

    @property
    def aspect_ratio(self) -> float:
        return self.image_width_px / self.image_height_px

    @property
    def megapixel(self) -> float:
        return round((self.image_width_px * self.image_height_px) / 1_000_000, 2)


# Standard Commercial Survey Drone Sensors
MAVIC_3_ENTERPRISE = CameraSensor(
    name="DJI Mavic 3 Enterprise (Wide)",
    sensor_width_mm=17.3,
    sensor_height_mm=13.0,
    focal_length_mm=12.29,
    image_width_px=5280,
    image_height_px=3956,
)

PHANTOM_4_RTK = CameraSensor(
    name="DJI Phantom 4 RTK",
    sensor_width_mm=13.2,
    sensor_height_mm=8.8,
    focal_length_mm=8.8,
    image_width_px=5472,
    image_height_px=3648,
)

MATRICE_300_P1 = CameraSensor(
    name="DJI Zenmuse P1 (35mm)",
    sensor_width_mm=35.9,
    sensor_height_mm=24.0,
    focal_length_mm=35.0,
    image_width_px=8192,
    image_height_px=5460,
)

MINI_3_PRO = CameraSensor(
    name="DJI Mini 3 Pro",
    sensor_width_mm=9.6,
    sensor_height_mm=7.2,
    focal_length_mm=6.72,
    image_width_px=8064,
    image_height_px=6048,
)


def calculate_gsd(sensor: CameraSensor, flight_altitude_m: float) -> float:
    """Calculates Ground Sampling Distance (GSD) in cm/pixel.
    
    Formula:
        GSD_h = (flight_altitude_m * 100 * sensor_width_mm) / (focal_length_mm * image_width_px)
    """
    if flight_altitude_m <= 0:
        raise ValueError("Flight altitude must be greater than zero.")
    if sensor.focal_length_mm <= 0:
        raise ValueError("Focal length must be greater than zero.")

    gsd_width = (flight_altitude_m * 100.0 * sensor.sensor_width_mm) / (
        sensor.focal_length_mm * sensor.image_width_px
    )
    return round(gsd_width, 3)


def calculate_flight_altitude(sensor: CameraSensor, target_gsd_cm: float) -> float:
    """Calculates required flight altitude in meters to achieve a target GSD in cm/pixel."""
    if target_gsd_cm <= 0:
        raise ValueError("Target GSD must be greater than zero.")
    
    altitude = (target_gsd_cm * sensor.focal_length_mm * sensor.image_width_px) / (
        100.0 * sensor.sensor_width_mm
    )
    return round(altitude, 2)


def calculate_footprint(sensor: CameraSensor, flight_altitude_m: float) -> Tuple[float, float]:
    """Calculates single ground photo footprint (width_m, height_m) at given altitude."""
    if flight_altitude_m <= 0:
        raise ValueError("Flight altitude must be greater than zero.")

    footprint_width = (flight_altitude_m * sensor.sensor_width_mm) / sensor.focal_length_mm
    footprint_height = (flight_altitude_m * sensor.sensor_height_mm) / sensor.focal_length_mm
    return (round(footprint_width, 2), round(footprint_height, 2))


def calculate_photo_spacing(
    footprint: Tuple[float, float], forward_overlap: float = 0.75, side_overlap: float = 0.65
) -> Tuple[float, float]:
    """Calculates spacing between consecutive triggers (baseline) and parallel flight lines (track spacing).
    
    Args:
        footprint: (width_m, height_m)
        forward_overlap: Decimal overlap between consecutive photos along flight line (e.g. 0.75 for 75%).
        side_overlap: Decimal overlap between adjacent flight lines (e.g. 0.65 for 65%).
        
    Returns:
        (trigger_interval_m, line_spacing_m)
    """
    if not (0.1 <= forward_overlap < 1.0):
        raise ValueError("Forward overlap must be between 0.1 and 0.99.")
    if not (0.1 <= side_overlap < 1.0):
        raise ValueError("Side overlap must be between 0.1 and 0.99.")

    width_m, height_m = footprint
    trigger_interval = height_m * (1.0 - forward_overlap)
    line_spacing = width_m * (1.0 - side_overlap)
    return (round(trigger_interval, 2), round(line_spacing, 2))


def estimate_mission_time(
    total_flight_distance_m: float,
    flight_speed_m_s: float = 8.0,
    turn_count: int = 0,
    turn_delay_s: float = 4.0,
) -> float:
    """Estimates total mission flight time in minutes including turn delays."""
    if total_flight_distance_m < 0 or flight_speed_m_s <= 0:
        raise ValueError("Flight distance must be >= 0 and flight speed > 0.")

    linear_time_s = total_flight_distance_m / flight_speed_m_s
    turn_time_s = turn_count * turn_delay_s
    total_time_s = linear_time_s + turn_time_s
    return round(total_time_s / 60.0, 2)


def estimate_battery_consumption(
    flight_time_min: float,
    battery_capacity_mah: float = 5000.0,
    avg_power_draw_w: float = 220.0,
    nominal_voltage_v: float = 15.4,
) -> Dict[str, Any]:
    """Estimates battery percentage consumed and safety margin."""
    if flight_time_min < 0 or battery_capacity_mah <= 0 or nominal_voltage_v <= 0:
        raise ValueError("Inputs must be positive numbers.")

    total_energy_wh = (battery_capacity_mah * nominal_voltage_v) / 1000.0
    energy_consumed_wh = avg_power_draw_w * (flight_time_min / 60.0)
    percent_consumed = (energy_consumed_wh / total_energy_wh) * 100.0
    remaining_percent = max(0.0, 100.0 - percent_consumed)

    return {
        "flight_time_min": flight_time_min,
        "energy_consumed_wh": round(energy_consumed_wh, 2),
        "total_energy_wh": round(total_energy_wh, 2),
        "percent_consumed": round(percent_consumed, 1),
        "remaining_percent": round(remaining_percent, 1),
        "is_within_safety_margin": remaining_percent >= 25.0,  # 25% RTH reserve
    }


def generate_grid_waypoints(
    min_lat: float,
    min_lon: float,
    max_lat: float,
    max_lon: float,
    altitude_m: float,
    line_spacing_m: float,
) -> List[Dict[str, Any]]:
    """Generates lawnmower survey flight waypoints for a rectangular bounding box."""
    if min_lat >= max_lat or min_lon >= max_lon:
        raise ValueError("Invalid bounding box: min coordinates must be strictly less than max.")
    if line_spacing_m <= 0 or altitude_m <= 0:
        raise ValueError("Line spacing and altitude must be positive.")

    # Approximate degrees per meter for latitude and longitude (at average latitude)
    avg_lat = (min_lat + max_lat) / 2.0
    lat_deg_per_meter = 1.0 / 111139.0
    lon_deg_per_meter = 1.0 / (111139.0 * math.cos(math.radians(avg_lat)))

    lat_step = line_spacing_m * lat_deg_per_meter
    waypoints = []
    current_lat = min_lat
    direction_forward = True
    index = 1

    while current_lat <= max_lat + (lat_step * 0.1):
        if direction_forward:
            p1 = {"index": index, "lat": round(current_lat, 7), "lon": round(min_lon, 7), "altitude_m": altitude_m}
            p2 = {"index": index + 1, "lat": round(current_lat, 7), "lon": round(max_lon, 7), "altitude_m": altitude_m}
        else:
            p1 = {"index": index, "lat": round(current_lat, 7), "lon": round(max_lon, 7), "altitude_m": altitude_m}
            p2 = {"index": index + 1, "lat": round(current_lat, 7), "lon": round(min_lon, 7), "altitude_m": altitude_m}

        waypoints.extend([p1, p2])
        index += 2
        current_lat += lat_step
        direction_forward = not direction_forward

    return waypoints


def export_geojson(waypoints: List[Dict[str, Any]], output_path: Optional[str] = None) -> Dict[str, Any]:
    """Formats waypoints into a standard GeoJSON FeatureCollection."""
    features = []

    # LineString for the full flight path
    coordinates = [[wp["lon"], wp["lat"], wp["altitude_m"]] for wp in waypoints]
    features.append({
        "type": "Feature",
        "properties": {
            "name": "Survey Flight Path",
            "waypoint_count": len(waypoints),
        },
        "geometry": {
            "type": "LineString",
            "coordinates": coordinates,
        },
    })

    # Individual Point features for each waypoint
    for wp in waypoints:
        features.append({
            "type": "Feature",
            "properties": {
                "index": wp["index"],
                "altitude_m": wp["altitude_m"],
            },
            "geometry": {
                "type": "Point",
                "coordinates": [wp["lon"], wp["lat"], wp["altitude_m"]],
            },
        })

    geojson_doc = {
        "type": "FeatureCollection",
        "features": features,
    }

    if output_path:
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(geojson_doc, f, indent=2)

    return geojson_doc
