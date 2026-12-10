# Phase 2 — prospective crossed model × Genesis benchmark (v2)

**Status:** Software calibration executed; actual model trials not executed. 60 planned runs. This expands the initial 48-run design with a fifth architecture fixture, before any model results were collected.

## Experimental arms

| Configuration | Genesis off | Genesis on |
|---|---:|---:|
| A (operator verifies exact Astra identifier/configuration) | 15 | 15 |
| B (operator verifies exact Terra identifier/configuration) | 15 | 15 |

Each of five held-out tasks receives three fresh independent sessions in each of the four cells. Keep both configurations fixed within the model comparison. Do not substitute model labels for actual identifiers or assume the model picker exposes equivalent API configurations.

**Treatment:** frozen Genesis skill, indexed experience, and its allowed supporting modules. **Control:** same general execution tools, runtime, libraries, input references, budgets and permissions without Genesis-specific content. This is a bundle-level comparison, not an isolated model-weight or instruction-only ablation.

## Five tasks

| ID | Task | Frozen technical gates to implement and validate privately before trial | Blinded review |
|---|---|---|---|
| branched-animal | New branched animal from aligned views | Valid finite mesh; face ceiling; landmark, silhouette and joint continuity tolerances; GLB loads | Anatomy, silhouette, joins |
| quadruped-walk | New rigged quadruped, looping walk | Clip exists and imports; expected duration; nonzero motion; world-space stance slip and loop discontinuity thresholds | Natural movement, stance |
| seeded-layout | New grid objectives and constraints | Spawn and objective reachability for every frozen seed; tile rules; collision and deterministic regeneration | Navigation, readability |
| interactive-lesson | New curriculum-aligned misconception lesson | Correct response evaluation; targeted feedback for predefined wrong answers; restart and keyboard behavior | Accuracy, age appropriateness, usefulness |
| architecture-pool-light | New building with recessed pool and day/night views | Editable scene and GLB import; basin void, closed floor/walls/steps, dimension and volume tolerances, valid material references, identical geometry between lighting variants, both rendered views and runtime probe | Construction credibility, surface quality, day/night lighting, water legibility |

The archived pool used for gate calibration is **not** a held-out fixture. The private operator must create new geometry and unseen references, lock technical gates and expected answers, validate all gates against sacrificial examples, and retain checksums. Do not distribute evaluator keys to either arm. Public repo materials cannot serve as genuinely unseen answers.

## Run procedure

1. Before running, record actual selectable model identifiers/configurations, effort, product/client, tool set, environment, skill commit, allowed resource paths and hashes. Verify model access; stop if either configuration cannot be identified or executed under comparable conditions.
2. Create and freeze the private fixtures, gate specifications, reviewer rubrics and budgets (time, tokens where observable, revisions, tool calls). Choose a nonzero uint32 randomization seed and record it. No changes after seeing test outcomes; any change starts a new version.
3. Generate the randomized block schedule using the script below. Start each run with a clean session and the same task brief. No access to previous trial outputs. Keep the allocation file private from reviewers.
4. Save the **first** submitted artifact before any evaluation feedback. Hash it and preserve relevant build/consumer logs. Then permit the same fixed correction allowance per arm. Store the final snapshot even if it fails.
5. Technical checks must run against actual delivered artifacts, not agent-reported PASS. Keep actual commands, output and versions.
6. Review first and final artifacts with unrelated random blinded IDs, two reviewers using anchored 0–2 scores. Adjudicate disagreement and record both original scores. Set acceptance-critical score thresholds privately before execution. The scorer accepts only the adjudicated boolean backed by raw review records; it does not conduct reviews.
7. Record every scheduled run with a terminal status (completed, timeout, budget_exhausted, tool_failure, incomplete). A missing snapshot fails that stage. A valid first snapshot is retained even if later revisions time out. A missing run record stays pending; never publish effect deltas from an unfinished cell.

## Outputs

Primary: first-pass acceptance (all technical and review gates). Secondary: final acceptance, revision count, defect diagnosis, repair outcome, elapsed time, tool calls, observable cost and separately measured visual quality. Use original runs.csv and reviews.csv for rich evidence; the JSON scorer consumes a deliberately minimal terminal-stage representation with links/hashes retained separately.

```sh
node scripts/calibrate_pool_gate.mjs
node scripts/model_benchmark.mjs self-test
node scripts/model_benchmark.mjs schedule 20261207 > private-schedule.json
node scripts/model_benchmark.mjs analyze private-schedule.json records.json > analysis.json
```

The example seed is for rehearsal only; use a privately recorded seed for the actual experiment. The schedule balances the four arms within each task/repetition block and shuffles block and arm order. Model slots A and B are not model identity evidence.

Minimal scorer record example (illustrative only; not a trial):
```json
{"run_id":"R001","status":"timeout","first":null,"final":null}
```
For an existing snapshot, use {"technical_pass":true,"review_pass":true,"artifact_sha256":"<actual 64 hex SHA-256>"} as the stage object. The scorer checks the record shape, not the digest of the actual artifact; verification is the operator's responsibility.

## Interpretation

Report counts and first/final acceptance rates by model, workflow and task. Risk differences are Genesis minus control within a model, and the interaction is B's risk difference minus A's. These are descriptive on the five frozen tasks; repeated attempts on a task are not independent task samples. With 15 trials per arm, uncertainty is substantial; no sweeping superiority claim or statistical-significance claim. If practical, expand to more privately held-out tasks before confirmatory analysis. Preserve negative and mixed results.

## Executed calibration

- [Pool gate calibration](../results/pool-gate-calibration.json): intact historical subset accepted, nine injected defects rejected. It checks expected named solids, closed and consistently oriented edges, per-group connectivity, nondegenerate triangles, positive signed volumes, expected bounds and volumes. It does not prove absence of self-intersections, correct pool void in the complete building, physical lighting, or architectural safety.
- [Benchmark scheduler and scorer self-test](../results/benchmark-harness-self-test.json): synthetic records test scheduling, missing data, timeout treatment and aggregation. No actual model observations.

The original 48-run plan remains preserved in the previous Git revision. No prospective model trials have been executed; no private fixture, live model configuration, budget or human review has yet been locked.

## Phase 3 preparation update

Five proposed fresh task cards and private preliminary machine evaluators are prepared. See [Phase 3 methodology](phase3-private-fixtures.md). Synthetic calibration passed 15/15; operator freeze, independent runtime and visual checks, and all 60 live trials remain pending.

## Phase 4 preparation update

Historical runtime and snapshot collection rehearsal completed; private draft allocation prepared. See [execution readiness](phase4-execution-readiness.md). Exact model identity, private isolation, operator freeze and reviewers remain unconfirmed; 0/60 independent trials started.
