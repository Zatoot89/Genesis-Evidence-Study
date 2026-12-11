# Genesis Evidence Study

A retrospective study of how measured feedback, procedural tools, and reusable workflows changed outputs across Genesis. The cases span 3D geometry, animation, procedural game layouts, Turtle graphics and educational software.

**Status:** Expanded retrospective engineering study; partial public asset archive. Independent AI-model evaluation is optional future work.

| Finding | Recorded result | Scope |
|---|---|---|
| Dragon animation | **20 clips** in the verified asset. V20 camera margin violations fell from **6 to 0** across 333 samples. | The wider framing increased RMS camera and zoom acceleration against the interpolated V19 track. |
| Adaptive 3D geometry | RMS correspondence error fell **22.2%** for the eel and **31.9%** for the handle at **2,048 faces each** | Two authored test shapes, with the best setting selected from a sweep. Artistic acceptance failed. |
| Procedural game layouts | **49.7× median paired speedup** across 30 recorded cases, with all 30 outputs reported identical | Runtime and output parity on the recorded cases. |
| Quadruped motion | The 30 Hz proxy test recorded about **50% less drift** | The candidate failed overall acceptance. |
| Turtle portrait | **24.2% lower full-image error** and SSIM **0.7479 → 0.8031** | One AI-generated portrait proxy. |
| Editable Turtle illustration | On one character, the gradient renderer used **32.8% fewer rectangles** with **15.2% lower masked image error**. | The hard-edged shield showed no improvement. |
| Turtle-to-3D | A contour edit widened MICA's exported head **0.76 → 0.88 m**. MICA and KION both passed their recorded Godot import and clip probes. | Two annotated designs with dedicated builders. |
| Architecture and pool construction | **13/13** geometry checks; 1.38 m recessed basin, five steps | R02-B; no structural certification. |
| Architecture optics | Pool ROI median luminance **0.12313 → 0.04022 → 0.14681** | Fixed-geometry R06; regression and refinement, not a quality score. |
| Educational software | **1,935 tutor and draft domain checks** passed | Local rules and mocked provider behavior. |

Read the [academic report](docs/study.md), the [Turtle case study](docs/turtle.md), and the [results table](results/summary.md). The [evidence catalog](evidence/README.md) maps each claim to its source. The [model evaluation protocol](protocol/README.md) specifies a 60-run exploratory comparison of two verified model configurations with and without Genesis.

## Phase 2 — controlled model evaluation

![Planned crossed model evaluation and executed calibration](figures/model-benchmark-design.svg)

[Phase 2 calibration report](results/phase2-calibration.md) · [60-run protocol](protocol/benchmark-v2.md). The archived pool was accepted and all nine deliberate mesh defects were rejected; the scheduling/scoring harness passed 14/14 synthetic checks. **0/60 actual model trials executed.**

### Phase 3 — fixture preparation

Five new task cards and private machine gates are prepared. **15/15 synthetic artifact calibration cases passed**; exact tasks and keys remain in a private operator pack. Full runtime and visual checks, verified model configurations and independent live trials remain pending. [Public methodology](protocol/phase3-private-fixtures.md) · [Calibration evidence](results/phase3-fixture-calibration.json).

### Phase 4 — runtime and evidence-capture rehearsal

Historical AZUR desktop/mobile browser checks passed in Chromium (software renderer), all five recovered architecture GLBs loaded with finite geometry, and 8/8 evidence-capture self-tests passed. WebGL2 is unavailable in the default headless context. The private 60-entry rehearsal schedule is prepared; **0/60 independent live trials have started**. [Execution readiness](protocol/phase4-execution-readiness.md) · [Runtime observations](results/phase4-runtime-rehearsal.json).

## Recovered historical studies — December 2026

[Geometry, multi-view reconstruction and civilization research](docs/recovered-research.md) adds original reports, source modules and figures, including:

- Nine recorded simplification candidates passed their local geometry gates; three reached about 90% triangle reduction.
- R14 fixed-budget radial interpolation error fell 75.8%, but triangle shape quality worsened and artistic acceptance failed.
- R5 and R6 improved synthetic-view reconstruction yet degraded the real front-reference comparison. R4 remained the accepted baseline.
- Feature normals improved the bushing and housing's recorded angular deviation without changing triangle coordinates.
- AKHET P07, P15 LOD source and P16 component contract are preserved with explicit recovery limits.

![Fixed-budget radial profile comparison](figures/recovered-nozzle.svg)

[Historical inventory and publication status](docs/archive-status.md) indexes 42 release records across eight recovered packages. [Architecture asset import](docs/architecture-asset-import.md) provides a verified non-overwriting route for the five full native models and 20 original render figures still outside Git.

## Original architectural figures

[Visual atlas and native asset inventory](docs/visual-atlas.md) includes separate original-derived pool and AZUR day/night previews, all 20 full-resolution figure identities, and five verified GLB identities. The full-size atlas and original models remain in the separately delivered supplement. [Quadruped LOD study](docs/quadruped-lod.md) adds historical lion/tiger/wolf quality evidence.

## Architecture research recovered

![Pool geometry, water optics and AZUR day/night preview](figures/architecture-preview.webp)

Read the [architecture case study](docs/architecture.md), [results](results/architecture.md) and [asset recovery record](evidence/architecture/recovery.md). Inspect the [original pool basin geometry subset](models/architecture/r02b-basin-subset.obj) and download the [interactive AZUR day/night example](examples/architecture/azur/AZUR_Interactive_Real_Estate.html). R01–R07, Experiment 66, AZUR and practical validation P01 are now represented; full-size renders and five native GLBs are recovered in a separate supplement, not yet committed.

## Explore the significant work

- [Genesis Engine skill](skills/genesis-engine/SKILL.md) includes the workflow, reference ledger, scripts, and offline lion and fox assets. Open the [skill guide](docs/skill.md) for executable examples and dependencies.
- [Dragon case study](docs/dragon.md) includes the animated cinematic preview, exact V15 GLB restoration, and measured wing, landing and camera results.
- [Project results gallery](docs/gallery.md) connects the verified examples across modeling, animation, games, materials, architecture, Turtle and educational publishing.

## Recalculate the results

From the repository root with Python 3.10 or newer:

```sh
python scripts/analyze.py --check
```

The script recomputes descriptive statistics from the included records and checks them against the published table. The original Blender, Godot, Turtle and educational workflows require their respective source archives and environments. Selected assets and reproducible examples are bundled. The catalog records external source archives for broader engine and benchmark workflows.

## Cite

Use [CITATION.cff](CITATION.cff) or cite this repository at the commit you reviewed. The [original retrospective](docs/retrospective-v1.md) is preserved with repository-local source pointers.
