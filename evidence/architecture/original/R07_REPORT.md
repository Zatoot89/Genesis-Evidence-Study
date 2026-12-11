# R07 — Organic and Interior Engineering

## Scope and controlled setup
Original R06-B geometry and optical/lighting route preserved except three sofas, four pool loungers and six palms, with two added solid-color material keys. Existing room layout, plant locations, cameras, 520×315 resolution, 8 hemisphere samples and 1 camera sample held constant. Additional furniture and palm cameras run on both geometry variants. No external visual assets. Source R06 and original Q40 master not edited.

## Findings
- Sofa geometry now has rounded Minkowski-style box cushions, separate frame, feet, decorative piping and accent pillows. Tested on one to four seats. The piping is continuous geometry, not individually simulated stitches.
- Loungers have real tilted backrests, headrests and separate feet/rails. These remain static, not articulated or ergonomically validated.
- Palms have seeded curved trunks, central rachises, folded curved leaflets and varying crown morphology. Six trees, 18 fronds and 36 leaflets per frond (3,888 leaflets total). Leaves deliberately remain open two-sided sheets; no wind, translucency or botanical validation.
- 509 mesh components, 276,468 triangles versus 433/103,736 in R06. The 380 named geometries outside the furniture and palm prefixes have exactly equal exported vertex and face arrays. New GLB reloads correctly, 26/26 automated checks passed. Geometry complexity is ~2.67× and not an aesthetic score.
- Terrace loungers and palm crown geometry show visible improvements. Interior remains dark; furniture close-up shows conspicuous procedural texture streaks and aliasing, the palm close-up still has jagged leaf edges. Do not designate R07 as the visual champion. No new interior lighting was implemented; this isolates geometry and avoids confounding the lighting study. No live WebGL verification, no collision/structural check, no human blind preference study.
- Initial generator command timed out after GLB and terrace image were saved; resumed detail generation and control run both exited 0. Timings across concurrent jobs are descriptive, not an equal-resource speed benchmark. All outputs checked for presence and archive integrity.

## Next milestone R08
Transfer the modules to an entirely original architectural design and independent product/organic assets. Add low-poly LOD, controlled UVs and antialiasing, evaluate CPU versus WebGL parity, compare historical champions and refuse promotion where measured or visual regressions remain. Keep the master intact until transfer and acceptance gates pass.
