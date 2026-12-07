---
name: genesis-industrial-surfaces-r09
description: Experimental implicit sectional geometry and subtractive cavities for code-generated 3D assets. Use when a closed solid with apertures is needed, and validate topology and approximation error before accepting the output.
---
# R09 experimental skill extension
Preserve the Q40 master. The eight R01–R07 modules are retained unchanged. R09 adds `modules/quality/industrial_surfaces_r09.py`.
- Use `SectionSolid(stations, exponent)` with strictly increasing longitudinal positions and positive width and section height. Station rows are x, half-width, low-z, high-z in metres.
- Compose negative-inside fields with `subtract(base, cutters)`. `wheel_void` is a lateral, radially bounded cavity. These are implicit level sets, not necessarily exact signed distance functions.
- `mesh_field` samples bounded fields and extracts closed isosurfaces. Supply padding beyond all surface extents. Sample at multiple resolutions; reject clipping, nonfinite values and unexpected topology. Resource use grows cubically as spacing decreases.
- Smooth only with a fresh error check. Never treat a vertex-level field residual as a global Hausdorff bound or clearance certification.
- For comparison use matched material, camera, lighting and resolution. Inspect silhouette, junctions, reflection continuity, wheel wells and all key views. Separate numerical validity from visual acceptance. Preserve regressions as candidates; do not automatically promote.
- `engine/r09.py` is a manually authored example; `engine/validate_transfer_r09.py` is independent transfer validation. Run both from the package root. No external meshes or textures required.
- Studio renderer is the historical Q13 orthographic approximation; do not claim actual global illumination or WebGL parity. R05/R06 remain available as experimental research modules, not integrated into this studio path.
