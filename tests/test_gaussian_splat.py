"""Unit tests for 3D Gaussian Splatting and Coordinate Transformation logic.
"""

import pytest
from skybuild.gaussian_splat import (
    CoordinateFrame,
    convert_coordinates,
    parse_ply_header,
    calculate_splat_bounds,
    validate_nanogs_manifest,
)


class TestCoordinateTransformations:
    def test_identity_transformation(self):
        pt = (100.0, 200.0, 300.0)
        res = convert_coordinates(pt, CoordinateFrame.UE5_LEFT_HANDED_Z_UP, CoordinateFrame.UE5_LEFT_HANDED_Z_UP)
        assert res == pt

    def test_ue5_to_webgl_roundtrip(self):
        # Point in UE5 cm
        ue_pt = (500.0, 300.0, 150.0)
        webgl_pt = convert_coordinates(ue_pt, CoordinateFrame.UE5_LEFT_HANDED_Z_UP, CoordinateFrame.WEBGL_RIGHT_HANDED_Y_UP)
        
        # In WebGL: X = UE_Y / 100 = 3.0, Y = UE_Z / 100 = 1.5, Z = -UE_X / 100 = -5.0
        assert webgl_pt == (3.0, 1.5, -5.0)

        # Roundtrip back to UE5
        roundtrip_pt = convert_coordinates(webgl_pt, CoordinateFrame.WEBGL_RIGHT_HANDED_Y_UP, CoordinateFrame.UE5_LEFT_HANDED_Z_UP)
        assert roundtrip_pt == ue_pt


class TestPLYHeaderParsing:
    def test_parse_valid_3dgs_header(self, sample_ply_gaussian_header: str):
        info = parse_ply_header(sample_ply_gaussian_header)
        assert info["is_ply"] is True
        assert info["vertex_count"] == 1000
        assert info["format"] == "binary_little_endian"
        assert info["is_gaussian_splat"] is True

    def test_parse_non_ply(self):
        info = parse_ply_header("random text file header")
        assert info["is_ply"] is False
        assert info["is_gaussian_splat"] is False


class TestBoundingBoxes:
    def test_calculate_splat_bounds(self):
        points = [
            (-10.0, -5.0, 0.0),
            (10.0, 5.0, 20.0),
            (0.0, 0.0, 10.0),
        ]
        bounds = calculate_splat_bounds(points)
        assert bounds["min"] == (-10.0, -5.0, 0.0)
        assert bounds["max"] == (10.0, 5.0, 20.0)
        assert bounds["center"] == (0.0, 0.0, 10.0)
        assert bounds["dimensions"] == (20.0, 10.0, 20.0)
        assert bounds["bounding_radius"] > 10.0


class TestNanoGSManifest:
    def test_valid_manifest(self):
        manifest = {
            "name": "Battersea_Site_Splat",
            "version": "1.0",
            "ply_path": "Plugins/NanoGS/Content/battersea.ply",
            "sh_degree": 3,
            "max_splats": 1500000,
        }
        valid, errors = validate_nanogs_manifest(manifest)
        assert valid is True
        assert len(errors) == 0

    def test_invalid_manifest(self):
        manifest = {
            "name": "Incomplete_Splat",
            "sh_degree": 5,  # invalid degree
        }
        valid, errors = validate_nanogs_manifest(manifest)
        assert valid is False
        assert len(errors) >= 3
