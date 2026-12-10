---
name: genesis-engine
description: Build and verify procedural 3D assets, quadruped animation, playable browser games and illustrated lessons with Genesis. Use for Leonardo Genesis, EduGenesis, GLB and sprite handoffs, diagnosing gait or import defects, and reusing prior project experiments.
---

# Genesis Engine

Start with the requested experience. Write down the subject, target device, camera, scale, motion, input method, required exports and what the user should see or do. Pick the closest tested route in [the evidence ledger](references/experience.md). Record inferred choices alongside the brief.

## Choose a route

- **Model or game.** Inspect the bundled model and runner under `assets/model/` and `assets/runner/`. Work on a project copy. For a new subject, choose shape landmarks, articulation, materials and a target silhouette before increasing detail. Follow [the modeling playbook](references/AGENT_WORKFLOW.md). Compare at the same camera and light every time.
- **Native illustration.** Locate the Leonardo Q40 package. Run `python genesis_v3.py catalog` and `plan` before selecting a preset. See [archived routes](references/route-results.json) for the specific formats previously exercised. Use a fresh output path, then run `verify` and open the actual artifact.
- **Native educational publication.** Locate Leonardo Q40 and EduGenesis V12.1. Run `python scripts/publish_tree.py --leo <q34work> --edu <EduGenesis_V12_1_Acceptance> --out <fresh-directory>` from this skill. For another topic, adapt the copied runner's lesson ID, visual, caption and acceptance assertion together. Keep original learning objectives and reference evidence accurate. Run the consumer check on the learner-facing edition. Full source packages are external dependencies; see the ledger for their locations.
- **Measured improvement across models.** Use the [independent trial protocol](references/PROTOCOL.md). Freeze the package and brief, record the actual client settings, and keep failures in the denominator. Label single-run observations as pilot evidence.

## Verify through the consumer

Record the producer version and source or output digest. Open the actual delivered scene, game or lesson and identify the object where it is used. Check an intentional defect on a disposable copy. A valid sibling PNG, old GLB, missing clip or wrong lesson slot can be a better test than a truncated file.

To check shipped identity and clip availability, run `python scripts/check_game_asset.py <shipped.glb> --sha256 <approved-source-digest> --clip Walk`. Compute the expected digest from the approved source before copying. A new digest computed only from the suspect file cannot detect a substitution.

For a quadruped, inspect front, profile, rear and gameplay views. Scrub the loop boundary and inspect planted feet in world space. During stance, measure displacement with controller motion included. A hovering paw can indicate a ground-origin problem. A paw that travels backward at a constant rate can indicate a mismatch between stride and controller speed. Isolate the cause before modifying anatomy. Verify the same pose and timing when a sprite is claimed to represent a 3D export.

For a game, exercise startup, player input, lane boundaries, collision, restart and completion on the fixed course. Force the fallback and repeat. Record measured frame times, device and renderer. Keep machine logic, browser interaction, artistic approval and target-device performance as separate results.

For educational assets, check exact file identity, visible placement, alt text, caption, answer consistency and grade appropriateness. Checksums prove byte identity. Academic and visual judgments require inspecting the content.

## Capture learning

For each material change, save the brief, smallest reproducer, observed symptom, affected component, changed parameter, matched before/after artifacts and test result. Mark confidence as observed on this asset, reproduced on a second asset, or untested. Promote a technique to the shared playbook after a held-out subject benefits. Give the user the playable or viewable result, reproduction command, and a short PASS/FAIL/UNTESTED record.

## Select later research by task

For skinned flying creatures, start with references/wing-method.md and references/wing-validation.json. Use scripts/cinematic/motion.py for easing and rotation blending and wing_motion.py for explicitly mapped ray pivots. Use a skinning-capable renderer for these assets. Read references/griffin-evidence.md for the sampled cross-species test and references/motion-evidence.md for transition diagnostics. Retrieve the full V14 package for the source GLB, rig builder, validator and renderer.

For industrial cutouts read references/industrial-method.md and use scripts/industrial_surfaces_r09.py. Check closed volume, connected components, genus, analytical volume error and points inside/outside the bore. See references/bore-evidence.md.

For product cameras use the Q67 expedition approach: compare candidate azimuths by visibility of named components, then inspect the image at matched scale. For timber and textile use the Q32 chair lesson: compare material direction and shadows, then inspect seams in the exported GLB. Offline triplanar shading and dominant-axis UV export can differ. For adaptive tutoring see references/tutoring-evidence.md for separate rule-based, mock-provider, browser and real-device test scopes.

## Route newer SDK research

- For registered SDK commands and RC29–RC37 provenance, read [SDK RC37](references/sdk-rc37.md). Discover the actual SDK launcher and run its capabilities command. This skill includes the research route and evidence. SDK execution requires the separate SDK runtime.
- For cinematic materials, choose RC37 as an opt-in matched review of the V20 dragon sequence. Freeze pose, geometry, scene and camera. Check foreground material change, background stability and highlight clipping with matched controls. The archived run covers 84 frames at 5 fps and 12 matched comparisons. See [sequence evidence](references/rc37-sequence.json). Full-rate playback and visual approval require separate evidence.
- For physical motion, check actual deformed vertices, clip boundaries, stance leakage and peak/RMS acceleration on independent denser samples. Preserve the accepted baseline if a candidate fails any mandatory gate. RC32–RC35 quadruped corrections remain rejected despite individual metric gains.
- For single-view character reconstruction, read [Turtle R6](references/turtle-r6.md). Keep R4 as the reference-quality baseline. Assess held-out views and attachment occlusion before accepting semantic component replacements. Synthetic isolated-mask improvements did not establish a better reconstruction of the original character.
- For a detailed static quadruped, start from the RC35 geometry and export checks used by the [wolf prototype](references/wolf-validation.json). Check the closed anatomy components apart from open hair cards, and budget geometry for the target runtime. This adapter has static evidence. Rigging and animation require new acceptance tests.

## Recovered geometry and construction routes

Consult [the recovered engineering route map](references/recovered-engineering.md) for implicit unions, mesh simplification, feature normals, multi-view depth, architecture optics and civilization component scheduling. Use the full historical package when required; the source excerpts alone do not supply a universal runtime. Keep the original accepted artifacts and separate numerical and artistic acceptance.
