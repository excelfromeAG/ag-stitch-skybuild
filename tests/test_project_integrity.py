"""Automated project integrity verification tests for HTML asset references, Vite build, and directory layout.
"""

import os
from skybuild.asset_validator import validate_project_assets


class TestProjectIntegrity:
    def test_all_referenced_assets_exist(self, project_root: str):
        result = validate_project_assets(project_root)
        assert result.is_valid, f"Missing referenced static assets: {result.missing_assets}"
        assert len(result.missing_assets) == 0

    def test_directory_structure(self, project_root: str):
        required_dirs = ["public", "src", "src/js", "src/styles", "docs", "skybuild", "tests"]
        for rel_dir in required_dirs:
            full_path = os.path.join(project_root, rel_dir)
            assert os.path.isdir(full_path), f"Expected directory '{rel_dir}' to exist at {full_path}"

    def test_entrypoints_exist(self, project_root: str):
        required_files = [
            "index.html",
            "drone-operations.html",
            "vite.config.js",
            "package.json",
            "src/js/main.js",
            "src/styles/style.css",
        ]
        for rel_file in required_files:
            full_path = os.path.join(project_root, rel_file)
            assert os.path.isfile(full_path), f"Expected file '{rel_file}' to exist at {full_path}"
