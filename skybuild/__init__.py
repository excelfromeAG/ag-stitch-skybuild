"""Skybuild Core Toolkit: Python infrastructure for Drone Operations, Photogrammetry, 3D Gaussian Splatting, and Site Monitoring.
"""

from .drone_mission import (
    CameraSensor,
    MAVIC_3_ENTERPRISE,
    PHANTOM_4_RTK,
    MATRICE_300_P1,
    MINI_3_PRO,
    calculate_gsd,
    calculate_flight_altitude,
    calculate_footprint,
    calculate_photo_spacing,
    estimate_mission_time,
    estimate_battery_consumption,
    generate_grid_waypoints,
    export_geojson,
)

from .gaussian_splat import (
    CoordinateFrame,
    convert_coordinates,
    parse_ply_header,
    calculate_splat_bounds,
    validate_nanogs_manifest,
)

from .site_reporter import (
    SiteInspection,
    generate_inspection_report,
    format_markdown_report,
)

from .asset_validator import (
    validate_project_assets,
    ProjectAssetValidationResult,
)

__version__ = "1.0.0"
__all__ = [
    "CameraSensor",
    "MAVIC_3_ENTERPRISE",
    "PHANTOM_4_RTK",
    "MATRICE_300_P1",
    "MINI_3_PRO",
    "calculate_gsd",
    "calculate_flight_altitude",
    "calculate_footprint",
    "calculate_photo_spacing",
    "estimate_mission_time",
    "estimate_battery_consumption",
    "generate_grid_waypoints",
    "export_geojson",
    "CoordinateFrame",
    "convert_coordinates",
    "parse_ply_header",
    "calculate_splat_bounds",
    "validate_nanogs_manifest",
    "SiteInspection",
    "generate_inspection_report",
    "format_markdown_report",
    "validate_project_assets",
    "ProjectAssetValidationResult",
]
