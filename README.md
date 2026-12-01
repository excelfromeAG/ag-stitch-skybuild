# SkybuildUK (`ag-stitch-skybuild`)

**Building the Future with Precision & Vision** — The SkybuildUK web platform and Python domain toolkit for commercial drone operations, construction site monitoring, and Unreal Engine 5 / 3D Gaussian Splatting (`NanoGS`) digital twin visualization.

---

## Overview

This repository combines a multi-page **Vite** frontend with a **Python** engineering toolkit (`skybuild`) and automated `pytest` verification suite:

1. **Web Platform (`index.html` & `drone-operations.html`)**
   - **Landing Page (`index.html`)**: Showcases SkybuildUK's core capabilities (Drone Operations, Construction Monitoring, Unreal Engine visualization) and leadership team in a dark-mode cyber aesthetic.
   - **Drone Operations Dashboard (`drone-operations.html`)**: Interactive operations portal integrating **Leaflet.js** mapping, fleet/sensor displays, and mission planning interfaces.

2. **Python Domain Toolkit (`skybuild/`)**
   - **`drone_mission.py`**: Photogrammetry math (Ground Sampling Distance, flight altitude, image footprint, photo spacing), commercial sensor profiles (`MAVIC_3_ENTERPRISE`, `PHANTOM_4_RTK`, `MATRICE_300_P1`, `MINI_3_PRO`), mission time & battery estimation, lawnmower grid waypoint generation, and GeoJSON export.
   - **`gaussian_splat.py`**: `NanoGS` 3D Gaussian Splatting utilities, PLY point-cloud header parsing, bounding-box calculations, manifest validation, and 3D coordinate frame conversions (`UE5_LEFT_HANDED_Z_UP` ↔ `WEBGL_RIGHT_HANDED_Y_UP` ↔ `COLMAP_OPENCV_Z_FORWARD`).
   - **`site_reporter.py`**: Automated UK CAA pre-flight compliance checks (NOTAM verification, risk assessment, battery reserve margin, active geofencing) and Markdown inspection report generation.
   - **`asset_validator.py`**: Scans root HTML files to verify that referenced static assets exist in `public/` or `src/`.

---

## Tech Stack

- **Frontend**: HTML5, CSS3 (NRG-inspired dark theme, glassmorphism), Vanilla ES Modules, [Vite](https://vitejs.dev/) (`^8.0.12`), Leaflet.js
- **Backend / Domain Logic**: Python 3 (`skybuild` package, standard library dataclasses & math)
- **Testing**: `pytest` (unit tests for mission math, Gaussian splat transforms, site reporting, and project asset integrity)
- **3D / Visualization Integration**: Unreal Engine 5 `NanoGS` plugin (linked via `Plugins/NanoGS`)

---

## Project Structure

```text
AG_Stitch_Skybuild/
├── docs/
│   ├── AGENTS.md                 # Specialized AI subagents & skills roster
│   ├── ARCHITECTURE.md           # System architecture and directory map
│   ├── DESIGN.md                 # Master Design System (NRG dark cyber theme)
│   └── references/               # UI layout references
├── Plugins/
│   └── NanoGS                    # Junction to NanoGaussianSplatting NanoGS plugin
├── public/                       # Static images, 3D scan previews, and icons
├── skybuild/                     # Core Python domain toolkit
│   ├── __init__.py
│   ├── asset_validator.py
│   ├── drone_mission.py
│   ├── gaussian_splat.py
│   └── site_reporter.py
├── src/
│   ├── js/main.js                # Navigation scroll & reveal observer logic
│   └── styles/style.css          # Design tokens, layout grid, and animations
├── tests/                        # Pytest test suite
│   ├── conftest.py
│   ├── test_drone_mission.py
│   ├── test_gaussian_splat.py
│   ├── test_project_integrity.py
│   └── test_site_reporter.py
├── dist/                         # Production build output
├── index.html                    # Main landing page entrypoint
├── drone-operations.html         # Interactive drone operations dashboard
├── package.json                  # NPM scripts and Vite devDependency
└── vite.config.js                # Multi-page Vite build configuration
```

---

## Getting Started

### Prerequisites
- **Node.js** (with `npm`) for the Vite frontend
- **Python 3** with `pytest` installed for the domain toolkit and test suite

### Installation
```bash
npm install
```

### Common Commands

| Command | Description |
| :--- | :--- |
| `npm run dev` | Start the Vite development server |
| `npm run build` | Build the multi-page production bundle into `dist/` |
| `npm run preview` | Preview the production build locally |
| `npm run test` | Run the full `pytest` suite (`python -m pytest -v`) |
| `npm run test:quick` | Run `pytest` in quiet mode (`python -m pytest -q`) |

---

## User Instructions

### 1. Using the Web Platform & Mission Planner
1. Start the local development server:
   ```bash
   npm run dev
   ```
   Open the local URL printed by Vite (typically `http://localhost:5173`).
2. **Landing Page (`index.html`)**: Browse SkybuildUK's capabilities, team profiles, and click **Explore Drone Operations** (or navigate to `/drone-operations.html`) to open the operations dashboard.
3. **Interactive Mission Planner Simulator (`drone-operations.html`)**:
   - **Select a Preset Site**: Choose **Battersea Redevelopment**, **Olympic Park Phase 2**, or **Wembley Infrastructure** to load pre-configured survey zones.
   - **Plan a Custom Path**: Click **Custom Path Planner** to draw waypoints directly on the Leaflet map, or use the location search bar + **Locate** to jump to a site.
   - **Run & Inspect Outputs**: Click **Launch Mission** to simulate the flight, **Compile AI Video** to generate the drive-through preview, or **Clear Path** / **Reset Simulator** to start over. Toggle between **2D Map Capture**, **3D Mesh View**, and **AI Video Drive-Through** in the capture outputs panel.

### 2. Using the Python Domain Toolkit (`skybuild`)
You can import `skybuild` directly in Python scripts or interactive sessions from the project root:

```python
from skybuild import (
    MAVIC_3_ENTERPRISE,
    calculate_gsd,
    calculate_flight_altitude,
    CoordinateFrame,
    convert_coordinates,
    SiteInspection,
    generate_inspection_report,
    format_markdown_report,
    validate_project_assets,
)

# 1. Photogrammetry planning
gsd_cm = calculate_gsd(MAVIC_3_ENTERPRISE, flight_altitude_m=60.0)
altitude_m = calculate_flight_altitude(MAVIC_3_ENTERPRISE, target_gsd_cm=1.5)

# 2. Coordinate conversion (UE5 cm <-> WebGL meters)
webgl_pt = convert_coordinates(
    (100.0, 200.0, 300.0),
    CoordinateFrame.UE5_LEFT_HANDED_Z_UP,
    CoordinateFrame.WEBGL_RIGHT_HANDED_Y_UP,
)

# 3. CAA compliance & Markdown audit report
inspection = SiteInspection(site_name="Battersea Phase 2", client_name="Skybuild Client")
report_md = format_markdown_report(generate_inspection_report(inspection))

# 4. Verify HTML static asset references
result = validate_project_assets(".")
assert result.is_valid, f"Missing assets: {result.missing_assets}"
```

### 3. Verifying & Building for Production
1. Run the test suite to verify photogrammetry math, coordinate transforms, compliance reporting, and HTML/public asset integrity:
   ```bash
   npm run test
   ```
2. Build and preview the production bundle:
   ```bash
   npm run build
   npm run preview
   ```

---

## Documentation

- [Architecture Overview](docs/ARCHITECTURE.md)
- [Design System](docs/DESIGN.md)
- [Autonomous Subagents & Skills](docs/AGENTS.md)

---

## Team

- **Saul Fitzpatrick** — Drone and Construction Expert
- **Ben Hiron-Grimes** — Unreal Engine Expert
