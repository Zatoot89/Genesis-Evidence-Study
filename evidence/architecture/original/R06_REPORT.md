# R06 — Environmental optics research

## Experimental design
R05 refined generator is the source; all three variants are newly rendered at 520 × 315, eight primary hemisphere directions and one camera sample, same camera, exposure, geometry, R04 materials and opaque lighting. Added a third camera at pool level. This is a matched control, not the historical 650px R05-B image. GLB remains byte-for-byte identical to R04/R05. No assets downloaded, no AI images. All 433 components and 103,736 triangles are unchanged.

- Control: `--legacy`, prior Schlick approximations, simplified water color and fixed fog.
- A: exact unpolarized dielectric Fresnel/Snell, parallel slab exit displacement and net incoherent internal reflection weights, multiscale analytic normal perturbation, depth-dependent water extinction and homogeneous colored atmospheric extinction. Underwater tile is shaded by the old opaque lighting engine, which treats the water surface as blocking sunlight. This causes a substantial visual regression (dark pool). Ocean ripples also show noise/aliasing.
- B: `--refined-optics` increases approximate wave footprint filtering and computes refracted solar visibility for pool tile hits, tracing backwards toward the nominal water plane and then toward the sun; approximate diffuse transmitted sky irradiance. Restores the pool's brightness and preserves scene reflections. This is a combined refinement, not a one-variable ablation. Ocean remains aliased; the tile illumination uses a flat interface and single refracted solar direction, not a full caustic or volumetric solution. Interior remains dark. Prefer B for pool scenes, retain control and A. No claim of photorealism or general superiority.

## Validation and limitations
23/23 independent mathematical checks: 2,001 angular samples, Snell law, TIR, energy conservation for lossless slab, passive absorption, Beer-Lambert law, analytic wave slopes against finite differences, slope filtering, time dependence, input rejection. 12 additional render/export checks (9 finite/nonnegative frames, 3 unchanged GLB hashes) passed. Normal incidence water interface reflectance 2.0373%; 18 mm glass slab normal transmission RGB ~91.53%, 91.76%, 91.71% with selected illustrative extinction. Wave spectra use deterministic sinusoidal components, no displaced geometry or fluid dynamics. Glass assumes parallel 18 mm pane (clerestory approximated), no general solid-medium tracking, limited recursion, no underwater camera support. Scene-aware reflection is limited to shallow recursion. Medium asymptote uses sky approximation, not full atmospheric scattering. No caustics, no GLB shader changes and no browser verification. Render timings are single-run observations, not controlled performance benchmarks; R05 control includes cold JIT effects. The pool ROI is an illustrative manually chosen image patch, not a water segmentation or visual-quality score.

## Reproduction
From root, install existing dependencies and set OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=4. Run:
```
python AUREON_Meridian_V1.1/engine/generate_r06.py --skill AUREON_Meridian_V1.1/engine/skill --out results/r06/control --width 520 --samples 8 --aa 1 --legacy
python AUREON_Meridian_V1.1/engine/generate_r06.py --skill AUREON_Meridian_V1.1/engine/skill --out results/r06/candidate --width 520 --samples 8 --aa 1
python AUREON_Meridian_V1.1/engine/generate_r06.py --skill AUREON_Meridian_V1.1/engine/skill --out results/r06/refined --width 520 --samples 8 --aa 1 --refined-optics
python test_r06.py
```
See results/r06 for all nine renders, linear arrays, comparison sheets, run logs, numerical tests and render metrics. The original master and R05 study were not modified. Next: R07 organic/interior engineering and better indoor light transport. Keep R06 as experimental additive extension, not a production default.
