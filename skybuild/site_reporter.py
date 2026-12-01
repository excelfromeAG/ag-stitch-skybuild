"""Site Inspection and Photogrammetry Audit Report Generator for SkybuildUK.
"""

from dataclasses import dataclass, field
from datetime import date
from typing import Dict, List, Any


@dataclass
class SiteInspection:
    site_name: str
    client_name: str
    survey_date: str = field(default_factory=lambda: date.today().isoformat())
    pilot_in_command: str = "Saul Fitzpatrick"
    caa_operator_id: str = "GBR-OP-SKYBUILD-2026"
    drone_model: str = "DJI Mavic 3 Enterprise"
    survey_area_hectares: float = 2.5
    total_images_captured: int = 420
    average_altitude_m: float = 60.0
    ground_sampling_distance_cm: float = 1.6
    weather_conditions: str = "Clear, Wind 8 knots, Temp 18°C"
    airspace_class: str = "Class G (Uncontrolled)"
    notam_checked: bool = True
    risk_assessment_completed: bool = True
    battery_reserve_ok: bool = True
    geofence_active: bool = True
    notes: str = "Standard progression monitoring survey completed with zero incidents."


def generate_inspection_report(inspection: SiteInspection) -> Dict[str, Any]:
    """Generates structured site inspection metrics and compliance assessment."""
    compliance_checks = [
        ("NOTAM Verification", inspection.notam_checked),
        ("Pre-flight Risk Assessment", inspection.risk_assessment_completed),
        ("Battery Reserve Margin (>=25%)", inspection.battery_reserve_ok),
        ("Active Geofencing", inspection.geofence_active),
    ]

    all_passed = all(status for _, status in compliance_checks)
    compliance_score = (sum(1 for _, status in compliance_checks if status) / len(compliance_checks)) * 100.0

    # Image density calculation (images per hectare)
    image_density = round(inspection.total_images_captured / max(0.1, inspection.survey_area_hectares), 1)

    return {
        "site_name": inspection.site_name,
        "client_name": inspection.client_name,
        "survey_date": inspection.survey_date,
        "pilot_in_command": inspection.pilot_in_command,
        "caa_operator_id": inspection.caa_operator_id,
        "drone_model": inspection.drone_model,
        "metrics": {
            "survey_area_hectares": inspection.survey_area_hectares,
            "total_images_captured": inspection.total_images_captured,
            "image_density_per_ha": image_density,
            "average_altitude_m": inspection.average_altitude_m,
            "ground_sampling_distance_cm": inspection.ground_sampling_distance_cm,
        },
        "environmental": {
            "weather_conditions": inspection.weather_conditions,
            "airspace_class": inspection.airspace_class,
        },
        "compliance": {
            "is_fully_compliant": all_passed,
            "compliance_score_percent": round(compliance_score, 1),
            "checks": [{"name": name, "passed": passed} for name, passed in compliance_checks],
        },
        "notes": inspection.notes,
    }


def format_markdown_report(report_data: Dict[str, Any]) -> str:
    """Formats inspection report into GitHub Flavored Markdown."""
    m = report_data["metrics"]
    c = report_data["compliance"]
    e = report_data["environmental"]

    status_badge = "✅ COMPLIANT" if c["is_fully_compliant"] else "⚠️ NON-COMPLIANT"

    checks_md = "\n".join(
        f"- [{'x' if check['passed'] else ' '}] {check['name']}"
        for check in c["checks"]
    )

    return f"""# SkybuildUK Drone Survey Audit Report

**Site:** {report_data['site_name']} | **Client:** {report_data['client_name']}
**Date:** {report_data['survey_date']} | **Status:** {status_badge}

---

## 1. Flight & Operator Metadata
- **Pilot in Command:** {report_data['pilot_in_command']}
- **CAA Operator ID:** `{report_data['caa_operator_id']}`
- **Drone Platform:** {report_data['drone_model']}
- **Airspace Classification:** {e['airspace_class']}
- **Meteorological Conditions:** {e['weather_conditions']}

## 2. Photogrammetry & Survey Metrics
| Metric | Value |
| :--- | :--- |
| **Survey Area** | {m['survey_area_hectares']} ha |
| **Images Captured** | {m['total_images_captured']} frames |
| **Image Density** | {m['image_density_per_ha']} photos/ha |
| **Average Altitude** | {m['average_altitude_m']} m AGL |
| **Estimated GSD** | {m['ground_sampling_distance_cm']} cm/pixel |

## 3. CAA Compliance & Safety Checklist
{checks_md}

**Compliance Rating:** {c['compliance_score_percent']}%

## 4. Field Observations
{report_data['notes']}
"""
