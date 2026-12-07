# R05 — realistic lighting research

## Controlled comparison
R04 geometry and deterministic procedural maps, camera, output resolution (650 x 393), exposure multiplier (.83), tone curve and viewing-ray glass/water code preserved. R04 GLB copied byte-for-byte, SHA-256 6f90b78f6905ba127b90bf86c0f0cefa0def43c68aa24ce21ae5d8c8e29ccff5. 433 components, 103,736 triangles, 24 embedded textures. R05 changes offline CPU illumination only, not the website or GLB materials/lights.

- A: 4 sun-disk samples (angular radius .018 rad, intentionally larger than real solar disk), 8 cosine-weighted hemisphere directions at primary opaque hit, fewer for recursive view rays, one approximate diffuse bounce, contact visibility and GGX direct BRDF. Single camera sample. Initial renders are dark, especially indoors.
- B: sky irradiance scale increased 1.05 -> 1.65; secondary bounce estimates sky visibility using 3 additional hemisphere rays and a bounded ambient proxy; 12 primary hemisphere directions and 2x2 subpixel samples. Not a single-variable comparison against A: three changes combined. Geometry unchanged. No claim of unbiased global illumination, complete optical transport or photorealism. Environment specular still approximate; visible low-sample shadow bands may remain; normal textures lack proper filtering; true glass refraction, transmission attenuation and water optics are deferred. R04 can still be preferable for legibility of interiors.
- Generic callback-based integrator provided alongside exact render scripts for A/B. Tests cover analytic open vs blocked cases and deterministic output, not all scenes.

## Validation
15 primary tests: sample unit vectors, bounds, cosine mean, GGX positivity and reciprocity, backside light rejection, 12,000 seeded ray comparisons with Q19 (material, distance, normals), ignore-material traversal, GLB SHA match, valid linear frames. Six integrator tests including bounded reflectance of six direct BRDF settings at normal incidence, open vs blocked scene, repeat and invalid sample count. Single warmed synthetic timing ~10.15 ms original vs ~5.14 ms new (about 1.97x; not a full-scene benchmark). Fixed 128-element stack assumes depth <128 (Q19 balanced median split). No WebGL or human perceptual acceptance. R04 archive/master unchanged.

## Reproduction
From study root, dependencies from prior versions. Use OPENBLAS_NUM_THREADS=1 and NUMBA_NUM_THREADS=4 for reported CPU setup.
```
python AUREON_Meridian_V1.1/engine/generate_r05.py --skill AUREON_Meridian_V1.1/engine/skill --out results/r05 --width 650 --samples 8 --aa 1
python AUREON_Meridian_V1.1/engine/generate_r05_refined.py --skill AUREON_Meridian_V1.1/engine/skill --out results/r05/refined --width 650 --samples 12 --aa 2
python test_r05.py
python test_integrator_r05.py
```
Keep the R04 baseline; recommend R06 environmental optics before declaring a new default, and further interior light transport work. No master replacement.

## Final render evidence and decision
Both 650x393 images completed for A and B; all saved linear arrays finite and nonnegative. A render times: terrace 13.11 s, interior 7.21 s. B: terrace 55.02 s, interior 93.90 s (CPU contention during final interior run; times not controlled benchmarks). Median linear luminance increased from .10959 to .12410 (terrace) and .05746 to .06658 (interior); brightness is not a perceptual quality score. B reduces edge aliasing and improves some shadow visibility, but interior upholstery is still too dark and low-sample illumination/reflection discontinuities remain. Keep R05-B as a research candidate, R04 as readability fallback. The generic callback adapter completed two 160x96 smoke renders with 4 primary hemisphere directions, 1 camera sample; those are not full-resolution reproduction or equality proof. No new 3D mesh was needed for this lighting-only experiment.
