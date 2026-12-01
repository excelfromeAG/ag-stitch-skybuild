# SkybuildUK Autonomous Subagents & Skills Roster

This directory documents the specialized AI subagents and custom skills generated to facilitate ongoing development and maintenance of SkybuildUK.

---

## 1. Registered Subagents

| Subagent Name | Role Description | Key Capabilities |
| :--- | :--- | :--- |
| `skybuild_drone_specialist` | Drone Operations & Photogrammetry Specialist | Mission grid planning, GSD / altitude calibration, Leaflet.js waypoint generation, CAA/FAA compliance audits, and battery safety reserve verification. |
| `skybuild_ue_viz_architect` | Unreal Engine 5 & 3DGS Visualization Architect | NanoGS plugin integration, 3D Gaussian Splat PLY parsing, coordinate frame transforms (UE5 <-> WebGL <-> COLMAP), and digital twin visualization pipelines. |
| `skybuild_frontend_engineer` | UI/UX & Frontend Engineer | NRG-inspired dark tech theme implementation, Vite multi-page performance optimization, CSS glassmorphism, and asset link integrity. |

---

## 2. Agent Skills

### `skybuild-drone-operations`
- **Location:** `C:\Users\benhi\.gemini\config\skills\skybuild-drone-operations\SKILL.md`
- **Usage:** Provides quick code snippets and best practices for photogrammetry calculations, sensor profiles (DJI Mavic 3 Enterprise, Phantom 4 RTK, Zenmuse P1), lawnmower flight path geometry, and CAA compliance audits.

### `skybuild-3d-splat-pipeline`
- **Location:** `C:\Users\benhi\.gemini\config\skills\skybuild-3d-splat-pipeline\SKILL.md`
- **Usage:** Handles 3D Gaussian Splatting (NanoGS) point cloud ingestion, PLY header validation, spherical harmonics configuration, and mathematical matrix transforms between UE5 left-handed centimeters and WebGL right-handed meters.

### `manage-skybuild-server`
- **Location:** `C:\Users\benhi\.gemini\config\skills\manage-skybuild-server\SKILL.md`
- **Usage:** Administrative SSH and SCP deployment commands to deploy the production build to `skybuild.uk` (`35.214.70.40`).
