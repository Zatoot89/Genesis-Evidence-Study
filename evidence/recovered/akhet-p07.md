# AKHET — P07 novel architecture challenge
Original Egyptian-inspired temple, not an archaeological reconstruction. All visual assets generated from code. The AI-generated concept image from the earlier turn was not loaded or used as a texture, mesh or render input.

## Skill provenance
Read recovered Leonardo Genesis V3.0 Q40 SKILL.md and release-v3/AGENT_WORKFLOW.md. Reused the Q13 rasterizer verbatim via AMAYORI P05/genesis_raster.py, perspective projection technique from P05, material-separated GLB export and corrected linear base-color factors from earlier P01/Q13. New geometry includes tapered pylon masonry, cavetto-inspired cornices, fluted shafts and bell capitals, glyph-inspired strokes (not genuine inscriptions), winged solar ornament, obelisks, palms and lotus pools. New render integrates directional shadow mapping with 9-sample filtering and approximate screen-space occlusion. All dimensions and artistic choices inferred. The final Q45 archive was not used. No master files modified.

## Run
`python -m pip install -r requirements.txt`
`python build.py --out generated --width 1500`

## Iterations
First render exposed a large ground triangle rejected by near-plane clipping. Tessellated the terrain, revised camera and lighting and reduced repetitive grain. Front inspection also revealed narrow lintel gaps, addressed by widening the lintel and cornice. Retained initial image and source. Final control uses identical camera and geometry, but disables shadow mapping, surface grain and approximate occlusion together; it is not a single-variable comparison.

## Acceptance
GLB reimport, finite coordinates and triangle counts checked; see stats.json. No exactly near-zero-area triangles at the stated 1e-12 m² threshold. No live GPU/Three.js playback, watertightness, archaeological review, independent-agent experiment or photorealism acceptance. Materials are simple glTF factors; procedural grain, shadows, sky and water glints belong to software rendering. No full global illumination, carved bas-relief sculpture or true water reflections. Repeated glyph-like forms are decorative and not readable historical text. The result remains stylized.
