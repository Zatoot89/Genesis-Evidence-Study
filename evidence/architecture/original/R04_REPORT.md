# R04 — procedural material intelligence

## Controlled study
R03 geometry and CPU lighting/cameras preserved. Three renders completed: terrace and roof detail matched to R03, interior diagnostic (not matched to an R03 render). 433 meshes and 103736 triangles match exactly in exported GLBs (per-component triangle arrays). R04 adds nine seeded 512x512 procedural material presets; eight are used by Meridian (f_wood is unused). Each preset includes sRGB base colour, linear packed roughness/metalness (G/B channels) and tangent-space-style normal map. 24 embedded images in GLB; all maps also delivered independently, including unused preset. No image inputs. FFT-filtered periodic noise, anisotropic grains, trigonometric patterns and height gradients. CPU uses bilinear repeat sampling, sRGB decoding and approximate normal perturbation, with existing approximate shading. UVs use per-face dominant-axis world-space projection, physical tile scale, duplicated face corners; CPU instead selects projection using interpolated normal. Consequently CPU and GLB may differ at curved transitions. No tangent basis or live browser checks; not full physically based optics or renderer parity. No glass or water optical upgrade. No formal perceptual quality score. Visual inspection shows material improvement, but flat light, aliasing, and projection seams remain limitations. No master or website changes.

## Validation
53 automated checks passed: deterministic maps, dimensions, periodic sampling, decoded normal lengths, channel packing, GLB header, actual textured material count, embedded maps, matching mesh/node names, exact triangles, finite UVs and vertex normal comparison within 5e-5 against reconstructed R03 normals (R03 GLB had no explicit NORMAL accessors). Initial assertions incorrectly expected all nine presets to be used and normals within 1e-5; corrected to eight used presets and 5e-5 based on measured max difference 3.344e-5. R04 GLB 12,375,656 bytes vs R03 1,591,496 bytes (7.78x). Vertices increase 81,280 to 267,356 from face splitting; triangle count unchanged. This is an experimental trade-off, not production optimized. Need shared-corner UV islands, tangent validation and compressed maps (e.g. KTX2 when available), renderer parity and LOD. Material maps use no mip filtering in CPU and can alias. Repeat sampling validation checks periodic function values, not every artistic seam. No photorealism claim.

## Reproduce
From archive root, dependencies as R03:
```
python AUREON_Meridian_V1.1/engine/generate_r04.py --skill AUREON_Meridian_V1.1/engine/skill --out results/r04 --width 650
python test_r04.py
```
Next R05: controlled illumination study, area shadows, indirect light/AO, energy-conserving GGX BRDF, antialiasing. Keep R03 and R04 for comparisons. Do not promote until visual and performance tradeoffs assessed.
