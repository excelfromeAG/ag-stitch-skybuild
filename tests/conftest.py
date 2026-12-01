"""Pytest fixtures and configuration for Skybuild tests.
"""

import os
import pytest
from skybuild.drone_mission import (
    MAVIC_3_ENTERPRISE,
    PHANTOM_4_RTK,
    MATRICE_300_P1,
    CameraSensor,
)
from skybuild.site_reporter import SiteInspection


@pytest.fixture
def project_root() -> str:
    """Returns absolute path to the AG_Stitch_Skybuild project root."""
    return os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


@pytest.fixture
def sample_mavic_sensor() -> CameraSensor:
    return MAVIC_3_ENTERPRISE


@pytest.fixture
def sample_p4_rtk_sensor() -> CameraSensor:
    return PHANTOM_4_RTK


@pytest.fixture
def sample_p1_sensor() -> CameraSensor:
    return MATRICE_300_P1


@pytest.fixture
def sample_site_inspection() -> SiteInspection:
    return SiteInspection(
        site_name="Battersea Power Station Ph.4",
        client_name="SkybuildUK Construction Group",
        survey_area_hectares=4.2,
        total_images_captured=680,
        average_altitude_m=75.0,
        ground_sampling_distance_cm=1.85,
    )


@pytest.fixture
def sample_ply_gaussian_header() -> str:
    return """ply
format binary_little_endian 1.0
element vertex 1000
property float x
property float y
property float z
property float nx
property float ny
property float nz
property float f_dc_0
property float f_dc_1
property float f_dc_2
property float opacity
property float scale_0
property float scale_1
property float scale_2
property float rot_0
property float rot_1
property float rot_2
property float rot_3
end_header
"""
