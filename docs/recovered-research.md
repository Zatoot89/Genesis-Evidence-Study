# Recovered geometry, reconstruction and civilization research

This expansion restores significant historical evidence omitted from the first retrospective. All measurements below are from the recovered original reports or JSON, not newly rendered experiments. Separate geometry metrics, image agreement and artistic acceptance.

## 1. Organic surfaces and mesh efficiency

The implicit surface experiment compares hard union, coarse smooth union and fine smooth union. At grid spacing 0.035, hard union yielded two components and 67,602 triangles; smooth fine yielded one component and 68,120 triangles. The hard union structural check failed despite watertight components. The coarse smooth candidate contained a degenerate face and failed its structural gate. Fine smooth passed the recorded structural check; its ground minimum was negative (-0.01151 in model units). Sphere convergence checks reduced maximum sampled radial error as spacing fell from 0.1 to 0.025, at higher triangle cost; not evidence of overall animal realism. [Original metrics](../evidence/recovered/implicit-surfaces-metrics.json).

A later simplification sweep tested three reduction budgets for a vase, a wrench and the smooth elephant body. All nine recorded candidates passed the defined topology, geometry, volume and sampled-error gates. At the highest reduction:

| Specimen | Original triangles | Reduced triangles | Relative volume error |
|---|---:|---:|---:|
| Vase | 59,504 | 5,950 | 0.116% |
| Wrench | 19,060 | 1,906 | 0.142% |
| Elephant body | 68,120 | 6,812 | 0.171% |

![Three 90 percent mesh reductions](../figures/recovered-simplification.svg)

*Figure R1. Triangle counts at the highest tested reduction. These are geometry-only gates, not rigging or runtime performance results.* [Original sweep](../evidence/recovered/mesh-simplification-metrics.json).

## 2. Reference mesh intelligence and normal preservation

R14 uses welded geometry diagnostics: edge incidence, vertex valence, shape quality, adjacent-face angle/centroid-distance curvature proxy and chord-error indicator. It sampled a flanged analytic solid at 20,001 radial profile locations and fixed both meshes at 3,584 triangles. Maximum radial interpolation error fell from 0.00754587 to 0.00182353 (75.8%); p95 fell 65.9%. Fifth-percentile triangle quality worsened from 0.740 to 0.499. Artistic acceptance failed. The sample is a radial graph with closed caps, not a functional bore or full-surface distance test. The curvature proxy is mesh-resolution dependent; it is not principal curvature.

![Fixed-budget radial error](../figures/recovered-nozzle.svg)

*Figure R2. Same triangle budget; reduced radial error but lower triangle shape quality.* [Original R14 report](../evidence/recovered/r14-reference-mesh.md).

R8 isolated a different variable: explicit feature normals with 30-degree splitting. On the inherited 2,048-face bushing, all-corner p95 angular deviation fell from 45.038 to 1.875 degrees without changing triangle coordinates. The 58,420-face housing went from 18.173 to 4.526 degrees. Eight configurations each passed five recorded local checks. The feature seams introduce duplicate position vertices; weld only for positional topology diagnostics, not rigging or attribute comparisons. Force-mesh import recomputed normals in the recorded environment; scene-geometry import preserved them. [Original report](../evidence/recovered/r8-surface-normals.md) and [metrics](../evidence/recovered/r8-normals-metrics.json).

## 3. Multi-view visual reconstruction and animation

Turtle R5 compared one-view and eight-view visual hulls against four held-out camera azimuths from a synthetic target. Mean silhouette IoU increased from 0.449472 to 0.982933. A parametric depth search recovered 1.26 versus injected 1.24 (1.61% error). The original front-reference MAE worsened from 16.19335 to 16.28677, so R4 remained the production choice. The synthetic views come from the R4 geometry; they cannot establish true reference depth. R5 added two rigid-component 2-second clips with six channels each, preserving 21 meshes; exact loop endpoint reproduction is not skin-weighted runtime validation.

R6 used isolated oracle component masks. Eight views improved mean held-out component IoU from 0.80599 to 0.98205 and mean symmetric nearest-surface-sample distance from 0.06035 to 0.01568. Independently replacing the head and arms caused attachment occlusions, increasing real front MAE from 16.19335 to 23.87865. A shared depth transform largely preserved attachments, but matched the synthetic target's generating prior. Combining semantic hulls with shared fit still worsened the real-front result. No R6 candidate was promoted.

![Synthetic versus original reference metrics](../figures/recovered-turtle.svg)

*Figure R3. Synthetic silhouette gain does not imply improvement on the original real reference. IoU and MAE are distinct metrics; higher IoU and lower MAE are desirable.* [R5 report](../evidence/recovered/turtle-r5.md) · [R6 report](../evidence/recovered/turtle-r6.md) · [R5 source](../evidence/recovered/source/turtle-r5.py) · [R6 source](../evidence/recovered/source/turtle-r6.py). The modules require the external historical parent packages.

## 4. AKHET and civilization transfer

AKHET P07 documents an original code-generated Egyptian-inspired temple, not an archaeological reconstruction. It reused the Q13 rasterizer via AMAYORI P05, perspective projection, material-separated GLB export and corrected linear base-color factors. New geometry included tapered pylon masonry, cornices, fluted shafts, bell capitals, decorative glyph-like strokes, obelisks, palms and lotus pools. A near-plane clipping issue prompted ground tessellation; front inspection prompted lintel fixes. Directional shadow mapping, nine-sample filtering and approximate occlusion were added. The recorded control disables three effects jointly, so it cannot isolate one lighting feature. [P07 original report](../evidence/recovered/akhet-p07.md).

The recovered P15 source exposes procedural LOD for organic sphinx and statue geometry, retains component identities and the P14 timeline, measures volume and bounds errors and compares rendered images. The P16 skill specifies dependency-aware component lifetimes and construction ordering, with an explicit requirement to preserve the Egyptian baseline until full migration parity. [P15 source](../evidence/recovered/source/akhet-p15-lod.py) · [P16 skill](../evidence/recovered/source/civilization-p16-SKILL.md).

The full P15 archive could be located but raw-byte access was denied by the file service. Native temple GLBs, full construction animations, lighting galleries and P15 numeric outcomes are therefore **not claimed recovered or validated** in this public tree. Do not present the source module or future feature plans as a completed multi-civilization engine.

## 5. Cross-case conclusions

The strongest engineering pattern is budget-aware allocation plus actual artifact verification: use constrained solids for openings, implicit blending when continuity matters, simplification with preserved topology, feature normals independent of triangle positions, calibrated views for depth, and attachment constraints when assembling parts. Better metrics can coexist with worse artist-facing output. Preserve failed candidates and record the exact consumer and representation. The existing [architecture case](architecture.md) and [dragon case](dragon.md) independently illustrate geometry versus lighting and geometry versus animation.

The historical report can be published as a scoped retrospective; the prospective independent-model protocol is a future investigation, not a prerequisite for documenting these observations. No universal first-attempt acceptance or causal AI-model performance result is claimed.

## Additional recovered AKHET source modules

[P11 architectural assemblies](../evidence/recovered/source/akhet-architecture.py) contain explicit level lifetimes. [Organic sculpture and palms](../evidence/recovered/source/akhet-organic.py) implements smooth implicit surfaces, marching cubes and procedural vegetation. [Periodic sandstone maps](../evidence/recovered/source/akhet-texture-engine.py) produces base color, normal, roughness, packed metallic-roughness and height maps from a seeded procedural field. These are original recovered source excerpts; they have not been run or independently validated in this publication pass. Parent construction, rendering and animation modules remain required. Raw access to the native temple GLB and construction GIF was denied.
