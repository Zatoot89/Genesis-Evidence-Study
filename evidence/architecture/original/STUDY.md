# Leonardo Genesis — Architecture Research R01
## Aim
Use AUREON Meridian as a controlled test subject to improve reusable original 3D geometry, not to add website features. Preserve the complete V3.0 Q40 master and AUREON V1.1. The baseline project in this archive contains its original files plus the separate `engine/generate_r01.py` candidate. No historical mesh was imported for this experiment: the candidate modifies the original Meridian construction source. All eleven included historical specialist Python files match their Q40 archive counterparts byte-for-byte. No AI imagery or downloaded visual assets.

## Observations from baseline
The roof is an X-axis loft with constant Y sections; slab edges are sharp; palms use segmented cylinders and sparse leaves. The terrace is a single solid with a superficial pool plane (not a basin), many surfaces have no baked microdetail, glass is a single plane, and the CPU shading uses limited direct lighting and recursive rays, not path tracing. The original scene is a concept, not a construction model.

## R01 geometry candidate
- Double-curvature shell adds up to 0.55 m crown inside the plan, zero at front/back outer roof edges. Upper and lower smooth grids with independently meshed fascia and separate bronze drip edges. Ceiling laths follow the new curve. The atrium clerestory remains based on the original X profile: a possible gap at the inset glazing head remains and must be checked in R02.
- Convex east wing slabs use 75 mm top/bottom fillets with five arc steps; plan corners stay sharp. Separate bronze edge reveals and pool-side drainage strips.
- Continuous swept tapered palm trunks and wider, denser fronds. Better crown density but still repetitive and missing bark relief. Trunk segmentation is removed, but the old ringed bark appearance is lost.
- All lighting/shading and materials retained for comparability. Roof, slab, trim and foliage changes are bundled in this first experiment, so effects cannot be attributed to individual algorithms without further ablation runs.

## Visual inspection
Hero: the canopy silhouette is fuller and the darker fascia line improves separation; east slab edges catch light more naturally and the palms are less sparse. Broad architectural masses, backdrop and ocean still look flat; roof edge line is slightly heavy and foliage aliasing is visible. Terrace: fascia and soffit are more legible, but reveal strips read as dark stripes and glazing remains flat. Aerial: canopy crown is clearly visible, east roof remains an untextured flat slab, deck and pool lack construction depth. No unconditional promotion of this candidate. Baseline retained in original `assets/` and side-by-side comparisons. All comparison views use matching resolution, camera and source lighting; the same renderer does not imply physically correct lighting.

## Next experiments (one primary variable per run)
| Run | Research objective | Evidence and visual gate |
|---|---|---|
| R02 | Semantic construction and topology: roof/glass intersection, actual pool cutout, stair/rail continuity, layered slabs, façade assemblies | Clay renders, detail views, sections; no visible gaps/floating elements, separate editable components; do not claim building-code compliance |
| R03 | General surface engine: adaptive tessellation, robust section frames, normal-offset shells, hard/smooth edge rules, concave footprints/holes | Curved detail comparison on Meridian and a second subject; correct silhouettes without faceting, clipping or inappropriate smoothing |
| R04 | Material system: metric UVs, procedural texture baking, stone/wood/bronze roughness and normal maps, layered glazing | Same camera close-ups; non-repeating material detail, credible scale, distinguish CPU shader from exported PBR |
| R05 | Lighting: finite sun, area lights, indirect bounce approximation or available path tracing, ambient contact, exposure | Fixed geometry and material comparison; visible depth and contact without crushed blacks or washed-out whites |
| R06 | Water and environment: real basin, depth attenuation, Fresnel/refraction, multi-scale waves, reflection, shore and natural terrain | Pool-edge and wide views; reflections consistent with scene, no repeating horizon grid |
| R07 | Organic assets and interiors: botanical branching, leaf distribution, detailed trunk profiles, original furniture, room layout | Multiple viewpoints, close-ups, scale and variety checks; no weaker replacement of historical specialists |
| R08 | Transfer and consolidation: generate an unrelated original building and one non-architecture subject with selected algorithms | Visual review of both, source/provenance, compare against strongest relevant baseline, then selectively promote modules into Genesis |

## Status and limits
Initial generation logged all three rendered views and GLB; the outer command timed out, so exit status was not confirmed. Archive and GLB header/JSON inspected; counts are descriptive, not formal quality tests. No live WebGL, full topology analysis, structural engineering, benchmark, or independent agent validation performed. Existing website is unchanged, and candidate is not silently substituted for its model. Q01 unavailable from earlier research; this extension does not attempt planetary recovery. EduGenesis separate. Preserve R01 even if later candidates outperform it.
