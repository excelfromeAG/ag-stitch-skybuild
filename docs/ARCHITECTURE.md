# SkybuildUK Project Architecture & Directory Layout

## Directory Structure
```
AG_Stitch_Skybuild/
├── docs/                             # Project documentation, design systems & references
│   ├── DESIGN.md                     # Master Design System (NRG dark cyber theme)
│   ├── AGENTS.md                     # Specialized AI Subagents and Skills guide
│   ├── ARCHITECTURE.md               # System architecture and directory map
│   └── references/                   # Reference mockups and raw data
│       └── nrg-site.jpeg             # UI layout reference image
├── Plugins/
│   └── NanoGS                        # NTFS Junction to D:\Projects\NanoGaussianSplatting\Plugins\NanoGS
├── public/                           # Static assets served directly by Vite
│   ├── Background.png
│   ├── 3d-scan.png
│   ├── battersea_3d.png
│   ├── olympic_3d.png
│   ├── wembley_3d.png
│   ├── ben.png
│   ├── saul.png
│   ├── icon.png
│   ├── icons.svg
│   └── favicon.svg
├── skybuild/                         # Core Python domain toolkit
│   ├── __init__.py                   # Package exports
│   ├── drone_mission.py              # GSD math, sensor profiles, GeoJSON flight paths
│   ├── gaussian_splat.py             # NanoGS 3D Gaussian Splatting & coordinate transforms
│   ├── site_reporter.py              # CAA audit report generator & compliance engine
│   └── asset_validator.py            # Automated HTML/public asset integrity checker
├── src/                              # Frontend source code
│   ├── js/
│   │   └── main.js                   # Master ES module script
│   └── styles/
│       └── style.css                 # Master CSS stylesheet (design tokens + animations)
├── tests/                            # Pytest test suite
│   ├── conftest.py                   # Pytest fixtures and mock sensors
│   ├── test_drone_mission.py         # 12 unit tests for photogrammetry and flight calculations
│   ├── test_gaussian_splat.py        # 7 unit tests for coordinate transforms and PLY parsing
│   ├── test_site_reporter.py         # 3 unit tests for site reporting and compliance
│   └── test_project_integrity.py     # 3 automated project structure & asset integrity tests
├── dist/                             # Optimized production build artifacts
├── index.html                        # Main landing page entrypoint
├── drone-operations.html             # Drone operations interactive dashboard entrypoint
├── package.json                      # NPM configuration and test scripts
└── vite.config.js                    # Multi-page Vite configuration
```

## Quick Commands
- **Run Frontend Dev Server:** `npm run dev`
- **Build Production Bundle:** `npm run build`
- **Preview Production Build:** `npm run preview`
- **Run Pytest Test Suite:** `npm run test` or `python -m pytest -v`
- **Run Quick Pytest Check:** `npm run test:quick`
