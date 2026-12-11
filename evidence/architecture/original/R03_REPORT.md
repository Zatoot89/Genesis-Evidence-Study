# R03 — adaptive surface engineering

## Controlled experiment
R02-B archived unchanged. R03 replaces only the roof shell and two drip sweeps. Same terrace camera, 650px width, materials, lighting, CPU renderer, and reference roof height function. Other geometry retained; 433 named meshes. 92,504 → 103,736 total triangles (+12.1%). Two R03 renders completed. Terrace comparison is nearly indistinguishable at this resolution. Roof detail is a diagnostic view, not a matched baseline. No new website release.

## Quantitative result
Dense independent triangular interpolation audit on 251×251 positions per skin (126,002 samples): baseline 100×25 grid, 9,996 shell triangles, max 2.360 mm, RMS 1.033 mm. Adaptive 87×57 grid, 19,832 shell triangles, max 1.138 mm, RMS 0.263 mm. Equal-sized uniform grid 87×57: max 0.959 mm, RMS 0.268 mm. Adaptive beats old baseline but does not dominate uniform at equal cost. The 1 mm refinement parameter controls directional probe estimates, not maximum global surface error. Measured max exceeds 1 mm. Keep R03 experimental; future selector should compare uniform/adaptive and enforce measured budget and error limits. No mathematical global guarantee for arbitrary high-frequency surfaces.

Drip profile changed from 100 rings × 10 sides to 71 × 19; analytical radial sagitta 1.713 → 0.477 mm. This is cross-section error only, not total swept-surface Hausdorff error. Parallel transport avoids arbitrary frame twist; no self-intersection proof. Shell is separated for shading/materials; a diagnostic welded copy is watertight with consistent winding. Vertical thickness, not true normal offset. All 14 R03 tests passed. Synthetic saddle transfer max 0.312 mm, tapered helix positive closed volume and 0.498 mm radial sagitta. This is component-level transfer, not generalization to a complete new subject.

## Reproduction
From study root, install numpy, trimesh, shapely>=2.1, pillow, numba, scipy. Run:
```
python AUREON_Meridian_V1.1/engine/generate_r03.py --skill AUREON_Meridian_V1.1/engine/skill --out results/r03 --width 650
python test_r03.py
```
The tests enrich surface_metrics.json with equal-budget and transfer comparisons. The R02-B tests also remain runnable with `python test_r02b.py`. Prior master and website unchanged. No WebGL checks, no architectural safety certification. No claim of photorealism. Next R04: procedural material textures, UVs, roughness, normal maps and controlled render comparisons; material changes should be exported to glTF and tested separately.
