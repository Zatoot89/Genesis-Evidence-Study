# Evidence catalog

The repository contains study records and source notes. Archive paths below identify where the included files came from. The archives supply the source builders and original binary artifacts. The preserved records retain the terminology and validation scope of their original projects.

| Case | Original record or archive member | Included evidence |
|---|---|---|
| R25 ring redistribution | `README(9).md`, `metrics(20261206-200800).json` | [Method](r25-method.md), [metrics](r25-metrics.json) |
| RC32 quadruped diagnostic | `Genesis_RC32_Validation.json` | [Validation](rc32-validation.json) |
| RC41 tapered contact | `metrics(7).json` | [Window metrics](rc41-contact.json) |
| GA/WFC layout generation | `benchmark.csv` | [Paired runs](wfc-benchmark.csv) |
| Turtle rig bridge | `metrics.json` from the R4 bridge run | [Export and track audit](turtle-rig-bridge.json) |
| Q40 SDK | `SMOKE_RESULTS.json` | [Packaging and installed-path smoke tests](sdk-smoke.json) |
| Zebra production guide | `Genesis_Zebra_Modeling_Guide.md` | [Guide](zebra-guide.md) |
| EduGenesis visuals | `verification.json` | [Frozen fixtures](edugenesis-verification.json) |
| Learning Studio V6.0 | `QA_V60.md` | [QA summary](learning-studio-v60-qa.md) |
| Leonardo Turtle V16 | `Leonardo_Turtle_V16.zip → README_V16.md, metrics_v16.json` | [Notes](turtle-v16-notes.md), [regional metrics](turtle-v16-metrics.json) |
| GVRE R4 | `Genesis_Turtle_R4_Complete.zip → README.md, results/metrics.json, results/trials.csv` | [Notes](turtle-r4-notes.md), [metrics](turtle-r4-metrics.json), [all trials](turtle-r4-trials.csv) |
| GVRE R12.2 | `README_R12_2.md` | [Reported results and scope](turtle-r12.2-notes.md) |
| MICA robot | `Genesis_MICA_Turtle_Robot.zip → README.md, out/validation.json` | [Rebuild instructions](mica-notes.md), [validation](mica-validation.json) |
| KION lion | `Genesis_KION_Turtle_Lion.zip → README.md, out/validation.json` | [Rebuild instructions](kion-notes.md), [validation](kion-validation.json) |

A recorded PASS applies to the stated test. Artistic review, runtime appearance and live-model behavior have their own acceptance criteria. R12.2's archived notes are available here. Its underlying per-run table was outside the recovered evidence set.

The two project figures in [the Turtle case study](../docs/turtle.md) are byte-for-byte copies of `Genesis_MICA_Turtle_Robot.zip → out/MICA_From_Turtle_To_3D.png` and `Genesis_KION_Turtle_Lion.zip → out/KION_Turtle_To_3D.png`.

## Expanded project records

| Case | Included evidence |
|---|---|
| Dragon V14–V20 animation and cinematic | [V14 validation](dragon/v14-validation.json), [V15 method](dragon/v15-method.md), [V15 validation](dragon/v15-validation.json), [V19 validation](dragon/v19-validation.json), [V20 method](dragon/v20-method.md), [V20 validation](dragon/v20-validation.json) |
| Q67 product rendering | [Archived expedition metrics](q67-materials.json) |
| Universal SDK RC1 | [Archived runtime and building validation](sdk-rc1-validation.json) |
| EduGenesis R75 | [Release validation summary](edugenesis-r75-release.md) |
| Genesis skill, game and native publication | [Bundled skill evidence ledger](../skills/genesis-engine/references/experience.md) |

The new visual exhibits come from the Genesis dragon V15 and V20 research packages, the Q67 expedition, the SDK RC1 building example, the EduGenesis R75 balanced-forces fixture, and the elephant and zebra modeling experiments. WebP exhibits were re-encoded from the project visuals with file metadata dropped. The dragon GLB is reconstructed byte-for-byte and verified against its source digest.

This public selection uses project-created scenes, synthetic fixtures, and summarized measurements. Transcripts, account-specific source URLs, school records and unreviewed archive dumps fall outside the evidence set.

## Architecture recovery

[R01 original study](architecture/original/STUDY.md) · [R02-B original report](architecture/original/R02B_REPORT.md) · [R05 original report](architecture/original/R05_REPORT.md) · [R06 original report](architecture/original/R06_REPORT.md) · [R06 raw metrics](architecture/original/r06-render_metrics.json) · [Archive hashes and native model inventory](architecture/recovery.md). The source archive member checks verified 753 historical records. Original full-size figures and native models are recovered in a separate supplement, not yet in this Git tree.


## Expanded historical research

| Case | Original reports and metrics |
|---|---|
| R5 synthetic multi-view and rigid animation | [R5 report](recovered/turtle-r5.md), [source](recovered/source/turtle-r5.py) |
| R6 semantic hull and attachment constraints | [R6 report](recovered/turtle-r6.md), [source](recovered/source/turtle-r6.py) |
| Implicit organic blending | [Original metrics](recovered/implicit-surfaces-metrics.json) |
| Mesh simplification sweep | [Original metrics](recovered/mesh-simplification-metrics.json) |
| R8 feature-aware normals | [Report](recovered/r8-surface-normals.md), [metrics](recovered/r8-normals-metrics.json) |
| R14 reference mesh intelligence | [Original report](recovered/r14-reference-mesh.md) |
| AKHET and civilization research | [P07 report](recovered/akhet-p07.md), [P15 LOD source](recovered/source/akhet-p15-lod.py), [P16 skill](recovered/source/civilization-p16-SKILL.md) |
| Historical recovery inventory | [Archive hashes and counts](recovered/archive-lineage.json) |

Source records retrieved from the user's research library and reviewed for inclusion; text formatting may differ from original archive bytes. JSON metrics reserialized without changing numeric values. These sources document historical observations, not fresh independent render runs.

## Additional source recovery — 2026-12-11

[Architecture visual inventory](architecture/visual-inventory.json) records all twenty full-size original images and five GLBs held in the verified supplement. [R02](architecture/original/R02_REPORT.md), [R03](architecture/original/R03_REPORT.md), [R04](architecture/original/R04_REPORT.md), [R07](architecture/original/R07_REPORT.md), [P01 validation](architecture/original/p01-VALIDATION.md) and [Experiment 66](architecture/original/experiment66-README.md) original reports are included. [Quadruped v0.6 original QA](recovered/quadrupeds-v06-qa.md) and [AKHET architectural](recovered/source/akhet-architecture.py), [organic](recovered/source/akhet-organic.py) and [texture](recovered/source/akhet-texture-engine.py) modules are recovered text; runtime parent dependencies are not fully bundled.
