"""Project Asset and HTML Link Integrity Verifier for SkybuildUK.
"""

from dataclasses import dataclass, field
import os
import re
from typing import List, Set, Dict, Any


@dataclass
class ProjectAssetValidationResult:
    is_valid: bool
    scanned_html_files: List[str]
    referenced_assets: List[str]
    missing_assets: List[str]
    existing_public_assets: List[str]
    warnings: List[str] = field(default_factory=list)


def validate_project_assets(project_root: str) -> ProjectAssetValidationResult:
    """Scans all HTML files in project root for <img> and <link> static asset paths,
    verifying they exist in public/ or src/.
    """
    public_dir = os.path.join(project_root, "public")
    existing_public = set(os.listdir(public_dir)) if os.path.exists(public_dir) else set()

    html_files = [f for f in os.listdir(project_root) if f.endswith(".html")]
    referenced_assets: Set[str] = set()
    missing_assets: List[str] = []
    warnings: List[str] = []

    # Regex to capture src="/asset.ext", href="/asset.ext", or url('/asset.ext')
    asset_regex = re.compile(r"""(?:src|href|url)\s*=\s*['"](/[^'"]+\.(?:png|jpg|jpeg|svg|ico|webp|mp4|webm))['"]""", re.IGNORECASE)
    css_url_regex = re.compile(r"""url\(['"]?(/[^'")\s]+\.(?:png|jpg|jpeg|svg|ico|webp))['"]?\)""", re.IGNORECASE)

    for html_file in html_files:
        file_path = os.path.join(project_root, html_file)
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read()

        for match in asset_regex.findall(content):
            referenced_assets.add(match)
        for match in css_url_regex.findall(content):
            referenced_assets.add(match)

    for asset_ref in referenced_assets:
        # e.g., '/Background.png' -> 'Background.png'
        filename = asset_ref.lstrip("/")
        # Check in public folder or root
        if filename not in existing_public and not os.path.exists(os.path.join(project_root, filename)):
            missing_assets.append(asset_ref)

    is_valid = len(missing_assets) == 0

    return ProjectAssetValidationResult(
        is_valid=is_valid,
        scanned_html_files=html_files,
        referenced_assets=sorted(list(referenced_assets)),
        missing_assets=sorted(missing_assets),
        existing_public_assets=sorted(list(existing_public)),
        warnings=warnings,
    )
