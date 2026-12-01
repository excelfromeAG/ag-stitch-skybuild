"""3D Gaussian Splatting (NanoGS) Tools, Coordinate Conversions, and PLY Point Cloud Parsers.
"""

from enum import Enum
import io
import math
import os
from typing import Dict, List, Optional, Tuple, Any, Union


class CoordinateFrame(Enum):
    """Supported 3D Coordinate Reference Frames."""
    UE5_LEFT_HANDED_Z_UP = "ue5_z_up_left_handed"          # X: Forward, Y: Right, Z: Up (cm)
    WEBGL_RIGHT_HANDED_Y_UP = "webgl_y_up_right_handed"    # X: Right, Y: Up, Z: Back/Forward (meters)
    COLMAP_OPENCV_Z_FORWARD = "colmap_opencv_z_forward"    # X: Right, Y: Down, Z: Forward


def convert_coordinates(
    point: Tuple[float, float, float],
    from_frame: CoordinateFrame,
    to_frame: CoordinateFrame,
    scale_factor: float = 1.0,
) -> Tuple[float, float, float]:
    """Converts a 3D coordinate between coordinate conventions.
    
    Defaults:
    - UE5 to WebGL: UE5 is (X, Y, Z) in cm -> WebGL (Y_ue5, Z_ue5, -X_ue5) / 100
    - WebGL to UE5: WebGL is (X, Y, Z) in meters -> UE5 (-Z_webgl * 100, X_webgl * 100, Y_webgl * 100)
    """
    if from_frame == to_frame:
        return (point[0] * scale_factor, point[1] * scale_factor, point[2] * scale_factor)

    x, y, z = point

    # Standard conversion pipeline: Convert from source to standard intermediate (UE5 cm)
    if from_frame == CoordinateFrame.UE5_LEFT_HANDED_Z_UP:
        ue_x, ue_y, ue_z = x, y, z
    elif from_frame == CoordinateFrame.WEBGL_RIGHT_HANDED_Y_UP:
        # WebGL (X: Right, Y: Up, Z: Back) to UE5 (X: Forward, Y: Right, Z: Up)
        ue_x = -z * 100.0
        ue_y = x * 100.0
        ue_z = y * 100.0
    elif from_frame == CoordinateFrame.COLMAP_OPENCV_Z_FORWARD:
        # COLMAP (X: Right, Y: Down, Z: Forward) to UE5
        ue_x = z * 100.0
        ue_y = x * 100.0
        ue_z = -y * 100.0
    else:
        raise ValueError(f"Unsupported source frame: {from_frame}")

    # Convert from UE5 cm to target frame
    if to_frame == CoordinateFrame.UE5_LEFT_HANDED_Z_UP:
        out_x, out_y, out_z = ue_x, ue_y, ue_z
    elif to_frame == CoordinateFrame.WEBGL_RIGHT_HANDED_Y_UP:
        out_x = (ue_y / 100.0)
        out_y = (ue_z / 100.0)
        out_z = -(ue_x / 100.0)
    elif to_frame == CoordinateFrame.COLMAP_OPENCV_Z_FORWARD:
        out_x = (ue_y / 100.0)
        out_y = -(ue_z / 100.0)
        out_z = (ue_x / 100.0)
    else:
        raise ValueError(f"Unsupported target frame: {to_frame}")

    return (
        round(out_x * scale_factor, 4),
        round(out_y * scale_factor, 4),
        round(out_z * scale_factor, 4),
    )


def parse_ply_header(source: Union[str, bytes, io.IOBase]) -> Dict[str, Any]:
    """Parses a PLY Gaussian Splat or Point Cloud header.
    
    Extracts format, vertex count, properties, and confirms if it conforms to 3D Gaussian Splatting spec.
    """
    if isinstance(source, bytes):
        lines = source.decode("ascii", errors="ignore").splitlines()
    elif isinstance(source, str):
        if "\n" in source or source.startswith("ply"):
            lines = source.splitlines()
        elif os.path.exists(source):
            with open(source, "r", encoding="ascii", errors="ignore") as f:
                lines = [f.readline() for _ in range(50)]
        else:
            lines = [source]
    else:
        lines = [source.readline().decode("ascii", errors="ignore") for _ in range(50)]

    header_info: Dict[str, Any] = {
        "is_ply": False,
        "format": "",
        "version": "",
        "vertex_count": 0,
        "properties": [],
        "is_gaussian_splat": False,
    }

    if not lines or not lines[0].strip() == "ply":
        return header_info

    header_info["is_ply"] = True
    in_vertex_element = False

    for line in lines:
        parts = line.strip().split()
        if not parts:
            continue

        if parts[0] == "format" and len(parts) >= 3:
            header_info["format"] = parts[1]
            header_info["version"] = parts[2]
        elif parts[0] == "element" and len(parts) >= 3:
            if parts[1] == "vertex":
                in_vertex_element = True
                header_info["vertex_count"] = int(parts[2])
            else:
                in_vertex_element = False
        elif parts[0] == "property" and in_vertex_element and len(parts) >= 3:
            prop_type, prop_name = parts[1], parts[2]
            header_info["properties"].append({"type": prop_type, "name": prop_name})
        elif parts[0] == "end_header":
            break

    prop_names = {p["name"] for p in header_info["properties"]}
    # Standard 3DGS has positions (x,y,z), normals or spherical harmonics (f_dc_*), scale (scale_*), and rotations (rot_*)
    gaussian_indicators = {"x", "y", "z", "opacity", "scale_0", "rot_0"}
    header_info["is_gaussian_splat"] = gaussian_indicators.issubset(prop_names)

    return header_info


def calculate_splat_bounds(points: List[Tuple[float, float, float]]) -> Dict[str, Any]:
    """Calculates axis-aligned bounding box (AABB), centroid, and bounding radius."""
    if not points:
        return {
            "min": (0.0, 0.0, 0.0),
            "max": (0.0, 0.0, 0.0),
            "center": (0.0, 0.0, 0.0),
            "dimensions": (0.0, 0.0, 0.0),
            "bounding_radius": 0.0,
        }

    min_x = min(p[0] for p in points)
    max_x = max(p[0] for p in points)
    min_y = min(p[1] for p in points)
    max_y = max(p[1] for p in points)
    min_z = min(p[2] for p in points)
    max_z = max(p[2] for p in points)

    center = (
        round((min_x + max_x) / 2.0, 3),
        round((min_y + max_y) / 2.0, 3),
        round((min_z + max_z) / 2.0, 3),
    )

    dimensions = (
        round(max_x - min_x, 3),
        round(max_y - min_y, 3),
        round(max_z - min_z, 3),
    )

    # Max distance from center
    radius = max(
        math.sqrt((p[0] - center[0]) ** 2 + (p[1] - center[1]) ** 2 + (p[2] - center[2]) ** 2)
        for p in points
    )

    return {
        "min": (round(min_x, 3), round(min_y, 3), round(min_z, 3)),
        "max": (round(max_x, 3), round(max_y, 3), round(max_z, 3)),
        "center": center,
        "dimensions": dimensions,
        "bounding_radius": round(radius, 3),
    }


def validate_nanogs_manifest(manifest: Dict[str, Any]) -> Tuple[bool, List[str]]:
    """Validates required properties for NanoGS plugin UE5 assets."""
    errors = []
    required_fields = ["name", "version", "ply_path", "sh_degree", "max_splats"]

    for field in required_fields:
        if field not in manifest:
            errors.append(f"Missing required field: '{field}'")

    if "sh_degree" in manifest and manifest["sh_degree"] not in (0, 1, 2, 3):
        errors.append(f"Invalid sh_degree: {manifest['sh_degree']}. Must be 0, 1, 2, or 3.")

    if "max_splats" in manifest and (not isinstance(manifest["max_splats"], int) or manifest["max_splats"] <= 0):
        errors.append("max_splats must be a positive integer.")

    return (len(errors) == 0, errors)
