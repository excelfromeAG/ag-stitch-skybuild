"""Unit tests for Site Survey Reporting and Compliance Assessment.
"""

from skybuild.site_reporter import (
    SiteInspection,
    generate_inspection_report,
    format_markdown_report,
)


class TestSiteReporter:
    def test_generate_inspection_report_compliant(self, sample_site_inspection: SiteInspection):
        report = generate_inspection_report(sample_site_inspection)
        assert report["site_name"] == "Battersea Power Station Ph.4"
        assert report["compliance"]["is_fully_compliant"] is True
        assert report["compliance"]["compliance_score_percent"] == 100.0
        assert report["metrics"]["image_density_per_ha"] > 100.0

    def test_generate_inspection_report_non_compliant(self):
        inspection = SiteInspection(
            site_name="Noncompliant Site",
            client_name="Test Client",
            notam_checked=False,
            risk_assessment_completed=False,
        )
        report = generate_inspection_report(inspection)
        assert report["compliance"]["is_fully_compliant"] is False
        assert report["compliance"]["compliance_score_percent"] < 100.0

    def test_format_markdown_report(self, sample_site_inspection: SiteInspection):
        report_data = generate_inspection_report(sample_site_inspection)
        md_text = format_markdown_report(report_data)
        assert "# SkybuildUK Drone Survey Audit Report" in md_text
        assert "Battersea Power Station Ph.4" in md_text
        assert "✅ COMPLIANT" in md_text
        assert "CAA Operator ID" in md_text
