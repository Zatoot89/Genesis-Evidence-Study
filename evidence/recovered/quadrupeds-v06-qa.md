# v0.6 scientific QA

## Executed tests

14 automated test cases passed (`reports/test.log`). For all 3 species: atlas dimensions, nonclipped alpha bounds, eight distinct directions, file hashes, GLB parsing, embedded PNG equivalence, UV and texture references, skin influence normalization, 13 joints and four clips, and separate trimesh scene import. Motion audits used 17 fractions per clip. Material deterministic generation and LOD ordering tested. This is structural validation, not game-engine acceptance.

| Species | Unique triangles | Frames | Max running edge stretch | Max stance sole height error |
|---|---:|---:|---:|---:|
| Lion | 223,932 | 136 | 2.357167 | 0.00008354 |
| Tiger | 144,418 | 136 | 2.357167 | 0.00008354 |
| Wolf | 144,386 | 136 | 2.082058 | 0.00008354 |

Each body has 27,892 vertices and 55,780 triangles, one connected watertight component, consistent winding. Skin weight sum max error is 0 in these runs. Morphs preserve leg kinematics, but species-specific gait is not validated; in-place animation requires world translation for foot locking. Max edge stretch does not measure all self-intersections. Source geometry counts exclude instance multiplication.

## LOD experiment

Identical seed and 512 px camera/lighting, compare high to medium/low. Alpha-premultiplied RGB MAE over the union of nonzero-alpha regions and full-image SSIM (includes background). No AI reference.

| LOD | Unique triangles | GLB bytes | Foreground MAE | Full SSIM |
|---|---:|---:|---:|---:|
| high | 407,492 | 13,057,876 | 0.0000 | 1.000000 |
| medium | 223,932 | 6,848,748 | 4.6053 | 0.966827 |
| low | 153,332 | 4,992,348 | 7.8530 | 0.949240 |

Medium removes 45.05% of unique triangles and 47.55% of file bytes. Low removes 62.37% of unique triangles. Medium retained for shipped atlas previews. This is a single-camera study and not general perceptual equivalence.

## PBR test

Generated maps embedded in all GLBs; actual direct-light VTK PBR still saved separately. Mean display-space luma on common opaque pixels: 85.27 baseline / 64.00 PBR. The direct-light result looked darker; do not promote. This is a negative lighting result, not a calibrated photometric assessment. No advanced global illumination or fur scattering demonstrated.

## Runtime status

Browser: UNVERIFIED. See `browser_test.json` for exact result. JavaScript syntax check passed. Godot runtime not tested. No AI preference benchmark or generalization beyond these three morphs. Archive integrity verified separately.

## Next gate

Prioritize true species-specific anatomy, continuous head/neck surface, calibrated PBR environment lighting, fur scattering, and blind same-brief preference tests. Establish target images and human scoring before claiming visual parity. Preserve seed/configuration and cost. Do not increase geometry complexity unless a measurable or reviewed visual benefit justifies it.
