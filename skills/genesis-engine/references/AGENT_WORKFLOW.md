# Agent playbook for new visual briefs

## 1. Establish the contract
Record subject, target formats and platform, silhouette and scale, camera, palette/material, lighting, motion, visual references (if authorized), budget, and what counts as success. Distinguish requirements from inferred design decisions. Do not send user references to third parties without authorization.

## 2. Select or design
Use `genesis_v3.py catalog` and `plan` to find specialist code. If the preset does not fulfill the actual brief, write an additive module in the user workspace. The catalog does not generate new geometry automatically. Inspect `release-v3/SKILL_Q39_HISTORY.md` and the associated changelogs for prior strengths and failures. Use the latest successful visual baseline, not necessarily the newest experiment.

| Task | Reusable approach | Review before promoting |
|---|---|---|
| 2D / icons / diagrams | Semantic vector layers, parametric paths, gradients and shared asset specifications | readability, shape, antialiasing, transparent edges, editable layers |
| Hard surfaces | Parametric cross sections, smooth lofts, bevels, material-separated geometry | silhouette, discontinuities, normals, real dimensions |
| Architecture | Repeated floor modules, façade systems, sampled lighting, shared scene objects | coherence, contact shadows, windows, circulation, occlusion |
| Organic models | Landmark ratios, smooth envelopes, directional fur, articulated gait | proportions, facial structure, joint motion, contact and silhouette |
| Product rendering | Material-separated meshes, analytic studio panels, roughness and clearcoat | highlight shape, reflections, realistic materials, accurate geometry |
| Interactive scenes | Common scene data, camera presets, software fallback and WebGL adapter | real browser/device input, camera clipping, resize, loading and accessibility |

## 3. Reference-guided reconstruction
A permitted visual reference is a measurement and composition guide, not an output texture. Extract landmarks, relative dimensions, silhouettes, material and motion cues; record uncertainty (single-view depth and occluded features are ambiguous). Start with broad geometry, compare matched view, then refine local anatomy/materials. For the lion study see `modules/quality/reference_guided.py` and `CHANGELOG_Q36R5.md`. Keep input references separate from procedural output. Do not treat AI-generated references as ground-truth physical motion.

## 4. Generate and improve
Use a fresh output directory per candidate; subprocess isolation is not a security sandbox. Execute trusted code only. Save the command, seed (where supported), parameters, source version, logs, and actual output. Compare against the brief and a baseline at matched camera/size/light when possible. Record defects and the specific affected functions, change those functions, then re-render. Revert or retain separate alternatives if there is regression. Automated file checks establish technical integrity only. A vision-capable agent or human must inspect actual renders. Do not invent scores or report unrun tests as PASS.

## 5. Deliver
Provide source, output artifacts, reproduction commands and manifest. State which settings are editable, dependencies, which formats actually exist, what was verified, unresolved defects and specific next action. For GLB check import and topology independently before production. For HTML run browser tests before asserting interactions work. The Q40 acceptance plan covers these checks.
