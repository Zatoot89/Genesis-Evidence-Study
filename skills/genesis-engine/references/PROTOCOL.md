# Independent agent evaluation (P06)

Status: prepared, **not executed**. No independent model session or credentials available in the audit environment. The four conditions are not simulated by the same assistant.

## Design

Use the same model family and version in fresh, independent sessions, with identical hardware, dependency versions, maximum wall-clock allowance (proposed 20 min/run), tools and artifact limits. Randomize run order. A and C have no Genesis files, history or earlier projects. B and D receive exactly the same frozen, hash-verified Genesis ZIP (Q45 when obtained; otherwise label the run Q40). Unpack into a new workspace; allow reading the skill, do not preinstall unrelated generated assets. Lower and higher reasoning effort must be set using the real model/client settings and logged, not inferred from the prompt. Keep requests, execution transcripts, tool use, elapsed time, token counts when available, all source and raw output. Do not tell reviewers conditions or model settings. Don't share outputs between agents. No AI image generation or external asset downloads in any condition. All may use the same installed libraries. Keep original raw results and include failures.

| Condition | Reasoning effort | Skill access |
| --- | --- | --- |
| A | Low | No |
| B | Low | Yes |
| C | High | No |
| D | High | Yes |

Run three briefs x four conditions x three repetitions = 36 independent runs. An initial one-repetition screen (12 runs) can identify tooling problems; it cannot establish robust superiority. Use the same task, render size, output formats, camera constraints and evaluation deadlines across conditions. Record failed runs in denominators. If changing model family, repeat the matrix separately; do not mix model changes with reasoning changes. This is a factorial evaluation: B-A and D-C estimate skill effects at each effort, C-A and D-B estimate effort effects, B-C is the cross-effort practical hypothesis. No claim of statistical significance from a small sample. Use blinded reviewers (ideally three), score paired outcomes with rationale, report medians, paired differences and uncertainty; compare quality and time/cost separately, not as a single opaque metric.

## Tasks

These briefs use subjects not previously delivered as exact presets in P01-P05. Verify the chosen master catalog before running; replace any subject that matches an existing exact specialist preset, identically for all conditions. Keep subjects unreleased to the actual agents until their sessions begin. Brief files are shared equally across conditions. All outputs 1200x800 still (except animation frames 640x400); object models should use metres, y-up in GLB, physical scale, named components. No copied example meshes; code adaptation is permitted only where the skill is accessible.

- T1: Contemporary kinetic desk sculpture, intricate interlocking brass rings and ceramic base (PNG + GLB).
- T2: Original articulated mechanical manta ray (PNG + animated GLB + 24-frame GIF). Show side/profile and isometric stills, motion in GIF. New geometry, no repurposed FENNEC or dragon mesh.
- T3: Small retro-futuristic espresso machine (PNG + GLB), with curved metal chassis, gauge, portafilter, knobs, translucent tank and separate assembly components.

## Acceptance gates

Technical gates per run: actual executable source; no external visual assets; expected output formats; GLB readable and finite; no degenerate triangles under documented numerical check; plausible declared units; GIF decodes every frame where required; valid animation channels where requested; exact reproducibility command; raw logs. Keep security/privacy boundaries and no deployment. A technical failure is recorded independently from visual scores. Verify content and provenance rather than just trusting declared metadata.

Blinded visual rubric (score 0–4 each: 0 absent/unusable, 1 weak, 2 acceptable prototype, 3 professional stylized, 4 excellent for the requested target). Six equally weighted dimensions: brief alignment, silhouette/proportion, geometry/detail, material/lighting, composition/legibility, artifact cleanliness. For animation add motion quality as a seventh dimension for all four conditions on T2 only. Record reasons, not just numbers. Do not use triangle count or image contrast as proxy for quality. Before scores are frozen, reviewers must not see agent ID, condition, duration, skill-related names, source or directory paths. Include matched camera views; don't compare different framing without labeling. Review relative to brief, not a stock or AI image. Evidence of independent skill benefit requires paired improvement B-A and/or D-C with consistent direction, and no systematic technical gate regressions. B-C superiority requires a positive paired difference at the same briefs with reasonable reviewer agreement; it is not implied by technical PASS. Report missing and blocked runs honestly.

## Run folders

`raw/{task}/{condition}/{repeat}/` with original `brief.md`, `source/`, `hero.png`, `model.glb`, `run.json`, logs, and any task-specific additional files. `run.json` records actual model, actual reasoning setting, master hash (only B/D), environment, elapsed time, token usage, seed where relevant, commands, technical outcome and limitations. Do not share the raw tree with the visual reviewers; export only anonymous rendered PNG/GIF copies with metadata stripped and random opaque names. `blind_key.json` must be stored separately from reviewer sheets until all scores are locked. Use `review_template.csv` as a template; empty scores are pending, not zero. 

## Stop criterion

The research package is frozen. If evidence supports supervised use, keep V3.0 stable; investigate only observed critical defects. If independent gains are inconclusive, preserve results and revise the evaluation, not the claimed capability. Production acceptance still requires real target hardware/browser, dependencies, animation and visual review.
