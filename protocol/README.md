# Prospective model evaluation

**Current protocol: [v2 — 60 planned trials](benchmark-v2.md).** The original 48-run protocol is preserved below for traceability; no model trials were run under it. Architecture was added before live data collection.

---

# Prospective model evaluation

**Status: proposed, no trials recorded.** Compare Astra and Terra with Genesis enabled and disabled. The treatment supplies a frozen Genesis skill and indexed project experience. Give both arms the same general execution tools, model-independent libraries and assets. This tests the workflow-and-experience bundle. A later ablation can isolate the value of retrieved examples from the workflow instructions.

## Design

Use four previously unseen fixtures, two model configurations, two workflow arms and three fresh attempts per cell (48 runs). Block by fixture and repetition, then randomize execution order with a recorded seed. Record exact model identifiers, reasoning settings and engine revision before starting. Lock the study inputs, evaluation keys, budgets and exclusion criteria in a dated commit. Use identical prompts, references, platform, tool permissions and ceilings on time, tool calls and revisions across arms. Count timeouts, incomplete artifacts and budget exhaustion in the denominator.

| Task | Required artifact | Technical gate to specify before the trial | Blinded review |
|---|---|---|---|
| Branched animal | Editable mesh, GLB, aligned views | Valid finite geometry, fixed per-task face limit, agreed landmark tolerance and silhouettes from unseen views | Anatomy, recognizable silhouette, absence of obvious joins |
| Quadruped walk | Rig, clip and game-runtime preview | Clip import, motion present, measured world-space paw slip and loop discontinuity within frozen thresholds | Natural motion and convincing stance |
| Seeded game layout | Playable build with fixed seeds | Required objectives reachable by the given movement rules, valid spawn, no forced collision | Readability and navigation |
| Misconception-specific lesson | Interactive lesson and feedback | Correct answer logic for the frozen examples, targeted hints, observable failure handling | Accuracy, specificity and usefulness of feedback |

Set numerical thresholds and anchor examples on a sacrificial fixture. Document them before the real runs. Keep expected answers, diagnostic thresholds and target comparisons hidden from agents. Review first-attempt and final artifacts in randomized order, using separate IDs unrelated to generation order. Two reviewers independently rate each rubric item on a three-point scale: 0 fails, 1 acceptable with defects, 2 meets the stated standard. Before execution, define the required score on each acceptance-critical item. Resolve disagreement by adjudication while retaining both original ratings.

## Observations and analysis

The primary outcome is first-pass acceptance (all frozen technical gates and required review scores). Secondary outcomes are final acceptance, revisions, failure recognition and repair, wall-clock time, tool calls and cost when observable. Freeze the first snapshot before feedback. Give every run the same maximum number of revisions and the same feedback channel. Capture visible build and tool evidence, including the first detectable defect, the agent's stated diagnosis, its attempted correction and the observed outcome.

Use [runs.csv](runs.csv) for the run-level record and [reviews.csv](reviews.csv) for reviewer observations. Save raw artifacts with run IDs, separating the arm and model mapping from reviewer-facing files. Report raw counts per model and task, their within-model Genesis deltas, and whether the delta differs by model. Show failures individually. Treat repetition within a task as repeated evidence for that fixture. Pixels and frames are measurements within an output. A four-fixture pilot supports exploratory estimates, with a larger unseen set needed for generalization.
