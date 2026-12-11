# Architecture: from surface proxies to construction and optical rendering

## Abstract

The omitted architectural research provides a controlled sequence of geometry, material, lighting, water-optics and runtime-transfer experiments on the fictional AUREON Meridian building. The original pool was a superficial plane. R02-B introduced a 1.38 m recessed basin with seven closed solids and five entry steps. R03 reduced measured roof interpolation RMS error from 1.033 to 0.263 mm, but a uniform equal-budget mesh achieved 0.268 mm and a lower maximum error. R04 preserved triangle counts while increasing GLB size substantially. R05 and R06 held geometry fixed while exposing an indoor-lighting deficit and a water-transmission regression. These findings are engineering results, not claims of architectural safety or photorealism.

![Recovered project render montage](../figures/architecture-preview.webp)

*Figure A1. Re-encoded 320 × 204 preview of four recovered original exhibits: pool construction inspection (upper left), R06 final pool comparison (upper right), AZUR daytime (lower left) and night-time (lower right). Full-resolution exhibits and original GLBs were recovered to a separate evidence supplement; see the [asset recovery record](../evidence/architecture/recovery.md).*

## Experimental sequence and findings

| Stage | Intervention | Recorded evidence and decision |
|---|---|---|
| R01 | Double-curvature roof, slab fillets, foliage | Visual improvements; flat ocean, pool plane and glazing remained; not promoted. |
| R02-B | Constrained Delaunay triangulation, aperture through terrace/site/sea, ring walls and floor, five steps | 76,152 → 92,504 triangles; 386 → 433 components; 13/13 checks. The seven basin solids were closed. Water still opaque. |
| R03 | Adaptive roof and parallel-transport drip sweeps | 14/14 checks; roof RMS 1.033 → 0.263 mm; 0.268 mm uniform at equal cost; adaptive maximum 1.138 vs uniform 0.959 mm. No clear equal-budget winner. |
| R04 | Seeded metric-scale texture maps and world projection | 53 checks; 24 embedded images, 8 used materials, 103,736 triangles unchanged; GLB 1,591,496 → 12,375,656 bytes. |
| R05 | Sampled sun, GGX, contact visibility, approximate bounce; refined sky and supersampling | 15 primary and 6 integrator checks. Interior remained too dark; retain R04 as readability fallback. |
| R06 | Fresnel/Snell, extinction, wave gradients, refracted solar visibility | 23/23 math and 12/12 render/export checks; first optical candidate darkened pool; refined route restored light. |
| R07 | Detailed sofas, loungers, palms | 26/26 checks; 509 components, 276,468 triangles; 380 untouched mesh arrays equal; visual champion not established. |

### Pool geometry versus appearance

R02-B uses planar triangulation with holes and extrusion with consistent winding and checked volumes. The pool aperture and real floor/wall/step solids are a geometric result; a plausible water surface alone is not evidence of a basin. Stair, frame and glazing geometry changed concurrently, so the full-scene comparison cannot isolate the effect of the pool. No hydraulic, waterproofing or structural certification. The [recovered basin OBJ](../models/architecture/r02b-basin-subset.obj) preserves the seven original component shapes as a position-welded, rounded inspection subset; [new subset checks](../evidence/architecture/basin-subset-validation.json) confirm closed edge incidence and positive volumes. [Construction source](../evidence/architecture/original/construction_r02b.py).

### Adaptive surface engineering

R03 sampled 126,002 roof-skin positions. The adaptive shell used 19,832 triangles versus 9,996 in the old shell, and overall scene triangles grew 12.1%. RMS fell 74.5% versus the old baseline; only 1.9% versus equal-budget uniform. The maximum error was 18.7% higher than uniform. The nominal 1 mm probe threshold is not a global maximum guarantee. Drip cross-section sagitta fell 1.713 → 0.477 mm, but this is not full swept-surface Hausdorff distance. Synthetic saddle and helix checks are component-level transfer.

![Roof RMS at different mesh budgets](../figures/architecture-roof-error.svg)

*Figure A2. Archived roof interpolation RMS values. Equal-budget uniform is the key control; lower is better.*

### Lighting as a distinct experimental variable

R05 maintained the R04 GLB digest `6f90b78f6905ba127b90bf86c0f0cefa0def43c68aa24ce21ae5d8c8e29ccff5`, 433 components and 103,736 triangles. Both 650 × 393 views completed. R05-B combined sky scale 1.05 → 1.65, additional bounce visibility rays, more hemisphere samples and 2 × 2 subpixel samples. Median linear luminance rose from 0.10959 to 0.12410 (terrace) and 0.05746 to 0.06658 (interior). Single observed render times increased 13.11 → 55.02 s and 7.21 → 93.90 s; CPU contention prevents a controlled performance claim. Neither brightness nor antialiasing alone establishes realism. Offline illumination was not exported as glTF lighting. [Lighting source](../evidence/architecture/original/lighting_r05.py).

### Water and environmental optics

R06 compares three newly rendered variants using the same 520 × 315 resolution, cameras, eight primary hemisphere directions and one camera sample. The original candidate modeled dielectric transport but wrongly treated the water interface as blocking sunlight in the opaque tile lighting path. Refinement approximated refracted solar visibility and transmitted sky irradiance, and adjusted wave filtering. The manually selected pool ROI median linear luminance was 0.12313 (control), 0.04022 (candidate) and 0.14681 (refined): -67.3% then 19.2% relative to control. The refinement is not a single-variable ablation and the ROI is not a perceptual quality score. The glass approximation assumes an 18 mm parallel slab, water has no displaced mesh or caustics, and the ocean still aliases. All three exports had the same GLB SHA-256; this is an offline optics change, not a changed 3D model. [Environmental optics source](../evidence/architecture/original/environment_r06.py).

![Pool region luminance across optical variants](../figures/architecture-pool-luminance.svg)

*Figure A3. Archived R06 ROI luminance; the dark-pool regression was detected and corrected. No error bars because these are single deterministic observations.*

## Transfer to other scenes and interactive lighting

**Experiment 66 desert villa:** simplified control 14,820 triangles / 140 parts; detailed villa 53,316 triangles / 549 parts, 114/114 generated files matched across two processes. The reported 23.37 s generation time is descriptive. The matched geometry/shadow comparison showed the value of construction detail and world-space shadows, but glass/water remained opaque; physical pool depth, collision and independent engine import were not validated.

**AZUR ([download the recovered interactive HTML](../examples/architecture/azur/AZUR_Interactive_Real_Estate.html)):** shared procedural scene graph of 2,049 objects and 24 selectable storeys; desktop 1440 × 900 and mobile 390 × 844 archived software-renderer checks passed for day/night, camera, zoom, keyboard and floor interaction, with no JS exceptions or horizontal overflow. Genuine interactive Canvas2D projection, not a static slideshow; painter sorting can produce occlusion artifacts. Optional Three.js adapter syntax checked only. No live WebGL or FPS evidence.

**AUREON P01 practical validation:** 433 meshes, 103,736 triangles, 24 embedded images; eight base-color factors repaired while original GLB binary chunk and geometry were retained. Archived Chromium software renderer showed changed pixels after orbit, zoom, keyboard and night controls. WebGL2 unavailable; live Three.js not run. The distinction between the offline optics, exported geometry, and interactive night-lighting route is essential.

## Implications for Genesis and AI-agent evaluation

1. Semantic construction must precede material polish: validate the void, solids, volumes and relationships before adding water.
2. Preserve equal-budget controls; increasing tessellation can hide the true contribution of adaptive allocation.
3. Treat optical interface, illumination transport, and exported PBR materials as different layers with separate invariants.
4. Keep negative results (dark pool, dark interiors, aliasing, size/mesh inflation) and fallback champions.
5. Require runtime evidence distinct from local mathematical tests. In the prospective model × skill experiment, use an unseen building, fixed cameras, common budget, source and asset hashes, geometric checks, blinded appearance ratings, and a separate runtime test on actual WebGL hardware. No agent effect size or statistical significance is inferred here.

## Evidence

[Original R01 study](../evidence/architecture/original/STUDY.md) · [R02-B](../evidence/architecture/original/R02B_REPORT.md) · [R05](../evidence/architecture/original/R05_REPORT.md) · [R06](../evidence/architecture/original/R06_REPORT.md) · [R06 raw measurements](../evidence/architecture/original/r06-render_metrics.json) · [Descriptive table](../results/architecture.md) · [Recovery and provenance](../evidence/architecture/recovery.md).

Archive checks verify historical bytes, not new rendering or independent reproduction. The study excludes personal information and real school data.

## Full historical report and visual sources

[R02 construction](../evidence/architecture/original/R02_REPORT.md) · [R03 adaptive surfaces](../evidence/architecture/original/R03_REPORT.md) · [R04 materials](../evidence/architecture/original/R04_REPORT.md) · [R07 organic and interiors](../evidence/architecture/original/R07_REPORT.md) · [P01 validation](../evidence/architecture/original/p01-VALIDATION.md) · [Experiment 66](../evidence/architecture/original/experiment66-README.md). See the [visual atlas](visual-atlas.md) for separate original-derived figures and full-size file identities. Full binary assets are still distributed separately.
