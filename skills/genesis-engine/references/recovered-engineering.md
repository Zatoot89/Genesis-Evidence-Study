# Recovered engineering route map

This is a research guide, not a claim that all historical runtime dependencies ship with this skill. Use [the recovered study](../../../docs/recovered-research.md) for original reports and metrics.

| Need | Route | Required acceptance |
|---|---|---|
| Closed pool or architectural aperture | Constrained planar triangulation with holes, extrusion and closed-volume checks | Inspect actual void, walls, floor, steps; verify original exports |
| Roof or radial profile | Compare fixed-budget uniform against curvature-based placement | Sample error and triangle shape quality, preserve both controls |
| Smooth organic junction | Implicit smooth union at documented grid spacing | Connectedness, degenerate faces, ground bounds, matched render |
| Lower face count | Topology-aware simplification sweep | Preserve topology, volume, sampled error; rig and runtime separately |
| Hard edges | Feature-aware explicit normals | Verify triangle positions, attributes, scene import; do not weld away seams blindly |
| Single reference / depth | Multi-view calibrated silhouette hull | Truly independent views; preserve R4 if original-reference result degrades |
| Semantic part replacement | Shared transform and attachment constraints | Inspect occlusion, face and garment alignment |
| Glass and pool optics | Separate geometry, illumination and transmission | Same geometry/camera; inspect underwater brightness and interior legibility |
| Construction animation | Component identities, lifetimes and support dependencies | Preserve original states and timelines; verify every transition, not camera orbit alone |

Source examples are in [recovered source](../../../evidence/recovered/source/) and [architecture source](../../../evidence/architecture/original/). AKHET P15/P16 dependencies are not fully bundled. Keep failures and fallbacks. Do not interpret an import PASS as visual quality, FPS, physically accurate lighting or independent model superiority.

Additional source references: [AKHET P11 assembly](../../../evidence/recovered/source/akhet-architecture.py), [organic sculpture](../../../evidence/recovered/source/akhet-organic.py), [periodic sandstone maps](../../../evidence/recovered/source/akhet-texture-engine.py). [Quadruped LOD study](../../../docs/quadruped-lod.md) documents a geometry/image trade-off, not runtime FPS. These historical source modules require their original dependencies; do not treat them as a new integrated engine.
