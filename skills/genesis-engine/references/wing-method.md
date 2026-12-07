---
name: genesis-cinematic-motion
description: Reusable motion timing and regression diagnostics for procedural creature cinematics.
---
# Genesis cinematic motion — V13 draft
For a user prompt, determine deliverable, references, constraints and measurable acceptance gates. Preserve the accepted asset and source hashes. Use scene-specific anatomy and rig mappings; do not assume a dragon rig applies to all subjects. Plan anticipation, action, recovery, and camera motion. Use quaternion interpolation and endpoint-matched paths. Render actual geometry, compare matched frames, run validation, and reject regressions. Deliver the best verified output, source and limits. Do not claim film quality, real animal motion extraction, or physical simulation without evidence. `motion.py` provides reusable easing and rotation blending; its trajectory and banking parameters are dragon-specific examples. V13 is an intermediate skill, not the final universal prompt.

## V14: articulated wing rays
- Preserve accepted mesh position/index arrays and legacy animation channels. Extend the rig with explicitly mapped ray pivots and skin membrane panels across neighboring rays.
- Run `python rig.py` then `python validate_scene.py`; inspect `validation.json` and `python render.py` previews before accepting. Candidate sweep uses provisional strain/floor limits; never infer film quality from passes.
- `wing_motion.py` accepts a creature-specific ray layout and produces lagged flex and eased fold envelopes. Do not assume that a new species uses the dragon's anatomy or indices.
- Keep old animation clips intact. Add new clips and test deformed legacy poses, loop endpoints and transition envelopes after export.
- The current fold is a partial sweep, not a complete wing stow. Full collision, distal articulation, muscle/spine simulation and material-aware membrane constraints remain required.
