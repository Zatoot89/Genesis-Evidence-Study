# Measuring improvements in the Genesis workflows

## Abstract

This retrospective examines changes to Genesis workflows across procedural geometry, character animation, game layouts, Turtle graphics and educational software. The archived comparisons include a 22.2% decrease in analytic-surface correspondence error at a fixed mesh budget and a 49.7× median paired speedup for a seeded layout generator. Turtle experiments recorded lower reference error, lower editable-vector complexity, and two working annotated-contour-to-animation prototypes. Several technically improved candidates failed broader acceptance. The evidence supports specific engineering claims. A prospective crossed experiment is proposed to estimate whether Genesis improves AI-agent performance.

## Research questions

1. Which changes improved a measurable outcome against a documented baseline?
2. Which improvements transferred to another asset, representation or runtime?
3. What additional observations would attribute improvement to the AI model, the Genesis workflow, or their interaction?

## Methods

We purposively selected available first-party project records with a baseline, a validation outcome or an explicit limitation. Source records are listed in the [evidence catalog](../evidence/README.md). The unit of analysis varies by case. A matched benchmark row is a generated layout, an image comparison is a selected render against a fixed reference, and a headless import probe checks an exported artifact. We report the original measurement scope for each. We recomputed descriptive statistics from archived observations and inspected the recorded acceptance decisions. Historical builds and live model runs were outside the retrospective analysis.

For a lower-is-better metric, relative reduction is 100 × (baseline − candidate) / baseline. For game layouts, compute baseline runtime divided by optimized runtime within each row, then take the median of those ratios. R25 RMS is sampled error against a corresponding point on an analytic swept surface. Image MAE is mean absolute error and SSIM is structural similarity. Their scales and crop conditions are source-specific and should be compared within an experiment.

The study design draws on HELM's use of common scenarios and multiple metrics, and on SWE-agent's treatment of the agent interface as an experimental factor. Those works motivate the prospective design. This repository distinguishes recalculation from the source records, execution of a source workflow, and independent reproduction. [Liang et al., 2022](https://arxiv.org/abs/2211.09110) · [Yang et al., 2024](https://arxiv.org/abs/2405.15793) · [ACM SIGSIM artifact evaluation](https://sigsim.acm.org/conf/pads/2022/blog/artifact-evaluation/)

## Results

**Geometry.** R25 moved a fixed budget of longitudinal rings toward higher-curvature areas. The eel metric improved from 0.0018023 to 0.0014017 with 2,048 faces. The same report includes a handle specimen and a fox reference with three closed contours in some sections. This bounds the method's applicability to bodies that a single cross-section loop can describe. Artistic acceptance failed, the settings were chosen on these specimens, and there was no held-out shape assessment. [Method](../evidence/r25-method.md) · [Measurements](../evidence/r25-metrics.json)

**Motion.** RC32 approximately halved measured drift on a proxy with injected slip in its 30 Hz check. The project rejected the candidate overall. RC41's contact correction reduced reported acceleration and jerk in the 15.05 s window. All variants agreed at 14.2 s. These results are diagnostic evidence at the sampled times and retain the source constraints on full-sequence acceptance. [RC32 validation](../evidence/rc32-validation.json) · [RC41 contact](../evidence/rc41-contact.json)

**Dragon cinematic.** V15 added clip 20 while preserving the geometry, skin weights and prior 19 clips. The runtime wing membrane correction lowered p95 strain by 6.0–9.8% across three sampled clips. V20 reduced sampled camera-margin violations from six to zero over 333 checks, with increased RMS camera and zoom acceleration versus the interpolated V19 track. The evidence concerns the original dragon and its recorded timeline. [Dragon case study](dragon.md)

**Procedural game layouts.** Two tile libraries, three grid sizes and five seeds per condition produced 30 paired timings. All paired outputs were flagged identical. The median speedup across the recorded cases was 49.7×. Layout connectivity varied across seeds. Acceptance for a playable level requires its own reachability and runtime measures. [WFC data](../evidence/wfc-benchmark.csv)

**Visual reconstruction and runtime transfer.** The strongest Turtle results cover three separate outcomes: closer reproduction of a 2D reference, more compact editable geometry for one illustration, and a controllable route from annotated contours to animated assets. R4 also showed that front-view similarity can leave side depth effectively unconstrained. The [Turtle case study](turtle.md) documents the comparisons and controls.

**Animal modeling, SDK and education.** The zebra guide transfers reference selection, landmarks, cross-sections and clay-silhouette checks from the elephant workflow. The reported model preference is a human observation without comparable runs. Q40 recorded installation and installed-path smoke checks. EduGenesis used known rendering fixtures and explicitly rejected unsupported anatomy. Learning Studio passed 1,935 tutor and draft domain checks covering 405 lessons and 304 seeds, using local rules and a mock provider. Learning outcomes and live-provider explanation quality require direct measurement. [Zebra guide](../evidence/zebra-guide.md) · [SDK smoke](../evidence/sdk-smoke.json) · [EduGenesis](../evidence/edugenesis-verification.json) · [Learning Studio](../evidence/learning-studio-v60-qa.md)

**Architecture, lighting and water.** R02-B introduced a recessed 1.38 m basin, five submerged entry steps and seven closed solids; 13/13 geometry checks passed. R03's roof RMS error fell 74.5% against an older lower-budget mesh but only 1.9% against the equal-budget uniform mesh. R04 preserved 103,736 triangles while GLB size grew 7.78×. In R06, holding geometry and GLB hash fixed exposed a pool ROI luminance regression (0.12313 → 0.04022) and refinement (0.14681), without establishing perceptual superiority. R05 indoor lighting remained too dark; AZUR and P01 established archived software-renderer interaction, not live WebGL. These experiments support layer-specific validation and negative-result retention. [Architecture case study](architecture.md) · [Descriptive results](../results/architecture.md) · [Recovery](../evidence/architecture/recovery.md)

## Discussion and limits

The most reusable pattern is to expose a representation the agent can inspect, choose a specific outcome to measure, compare against a stable baseline, and preserve failures alongside accepted candidates. A fixed triangle budget supported a meaningful geometry comparison. The R4 depth experiment, by contrast, revealed a variable that the original view could not constrain. Runtime probes caught missing clips in MICA and KION. Each intervention targets a distinct failure mode.

Project selection favored recoverable records. Some candidates were tuned and scored on the same references. Pixels, frames and benchmark timing rows cannot substitute for independent subjects or blinded judgments. Runtime and compatibility reports depend on the recorded environment. The examples provide no defensible estimate of an Astra–Terra effect or statistical significance across Turtle tasks. The [prospective model protocol](../protocol/README.md) specifies what to collect next. The [calculated results](../results/summary.md) are descriptive and can be regenerated locally.

## Prospective evaluation calibration (Phase 2)

The planned crossed design was expanded from four to five tasks (60 planned runs) before live observations, adding architecture with pool construction and day/night lighting. A sacrificial archived pool subset passed the implemented geometry checks and nine injected defects were correctly rejected. The randomized scheduler and scorer passed 14/14 synthetic tests. These are software-calibration observations, not independent artistic or model comparisons. No actual model trials have been executed. [Protocol](../protocol/benchmark-v2.md) · [Calibration report](../results/phase2-calibration.md).

## Phase 3 fixture calibration

Five proposed fresh task contracts and preliminary artifact gates were prepared separately from the public study. Each was calibrated against a machine-positive synthetic sample, an injected fault and missing source: 15/15 classifications matched expectations. Actual model trials and full technical acceptance remain zero. The private pack is not published to avoid exposing evaluation details; its digest and limitations are recorded in the [Phase 3 methodology](../protocol/phase3-private-fixtures.md) and [calibration record](../results/phase3-fixture-calibration.json).

## Phase 4 runtime rehearsal

A new execution of the historical AZUR browser test passed at desktop and mobile viewports using the software renderer. Five original architecture GLBs loaded as finite geometry via trimesh; the default headless WebGL2 probe failed. Eight synthetic evidence-capture tests passed. These observations support execution readiness, not model-performance inference or independent visual acceptance. No live trials have started. [Rehearsal report](../protocol/phase4-execution-readiness.md).


## Expanded retrospective: geometry and civilization research

The recovered [geometry and civilization studies](recovered-research.md) extend the engineering record without changing the causal status of the prospective AI experiment. Nine simplification candidates passed their recorded geometry gates, including roughly 90% reductions for a vase, wrench and elephant body; relative volume errors were 0.116%, 0.142% and 0.171%. At 3,584 triangles, R14 radial profile maximum error decreased 75.8% while fifth-percentile triangle quality deteriorated, and artistic acceptance failed. R8 feature normals reduced angular deviation without changing triangle positions. In R5/R6, large synthetic-view IoU gains did not transfer to the original front-reference MAE; attachment-aware assembly remained necessary. AKHET provides historical evidence of technique reuse for a new fictional architectural style, not general civilization-engine parity.

**Conclusion.** The evidence supports reusable, bounded engineering techniques and a disciplined baseline/comparison/validation workflow, rather than a demonstrated universal asset generator or an estimated causal model effect. The retrospective is suitable for dissemination as a scoped technical report once its publication and asset-rights review is complete; the independent AI-agent comparison remains future work. See [archive and publication status](archive-status.md) for missing native assets, recovery anchors, and coverage limitations.

## Additional historical source recovery (2026-12-11)

Original architecture reports for R02, R03, R04, R07, P01 and Experiment 66 now accompany the previously catalogued findings. The R04 report distinguishes vertex splitting and file-size increase from unchanged triangle geometry, and R07 reports 380 retained mesh arrays exactly equal despite added furniture and palms. The recovered quadruped v0.6 report adds a matched level-of-detail experiment: 45.05% fewer unique triangles at the medium setting, full-image SSIM 0.966827, with a rejected darker direct-light PBR result. These are archived observations, not independent fresh builds. [Architecture atlas](visual-atlas.md) · [Quadruped study](quadruped-lod.md).
