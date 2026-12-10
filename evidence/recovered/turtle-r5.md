# Genesis × Turtle R5 — Multi-view depth and animation pilot

## Result and decision
R4 is preserved as the production model. R5 validates an algorithm on synthetic views and adds a rigid-component animation pilot to unchanged R4 geometry. No new authentic views of the user reference are available. All additional views are rendered from R4 geometry with a known depth multiplier of 1.24. Do not interpret the held-out silhouette IoU as true reconstruction accuracy, photorealism, or independent validation. The fit worsens foreground MAE against the real Turtle front target slightly (16.19335 to 16.28677); it is not promoted.

## Reconstruction
The visual hull intersects calibrated orthographic silhouette signed-distance fields on a 0.035-unit grid; marching cubes yields a closed mesh. One view uses the bounding box as an arbitrary depth prior. Four held-out azimuths are 11.25, 56.25, 101.25, 146.25 degrees. The 8-view hull improves average held-out silhouette IoU from 0.449472 to 0.982933; internal concavities and separate components remain unresolved. Parametric fit searches 10 candidate scales using only the 90-degree silhouette, recovering 1.26 vs known 1.24 (1.61% relative error), and achieves 0.991449 mean held-out IoU versus 0.901856 for R4 unchanged. These synthetic tests use the same model family and known cameras. The fitted model is for research only. See results/metrics.json and all masks and exported hull GLBs. Reference method: Laurentini, The Visual Hull Concept for Silhouette-Based Image Understanding (1994), DOI 10.1109/34.273735.

## Animation
The new GLB preserves all 21 R4 meshes and adds five rigid pivots and two 2-second clips with six channels each. 33 keyframes per clip were rendered directly with the authored transforms using the Genesis renderer. Both loops reproduce their endpoints exactly before GIF encoding. Rest transforms are identity on reimport. These are rigid parts, not skin-weighted animation; collision, foot contact and external engine playback are not validated. See results/animation_metrics.json. No reference raster is embedded in the character GLB.

## Reproduction
1. Extract this archive. Extract the included Genesis_Turtle_R4_Complete.zip in the same parent directory as GVRE_R5. Then extract its nested Genesis_Turtle_R3_Complete.zip in that same parent directory. You should have sibling GVRE_R3, GVRE_R4, and GVRE_R5 folders.
2. Install the pinned dependencies in GVRE_R5/requirements.txt (Python and VTK offscreen OpenGL support required). Optionally set GVRE_R3 and GVRE_R4 environment variables to alternative directories.
3. Run `python GVRE_R5/r5.py` and `python GVRE_R5/animate.py`. Both scripts write their outputs under GVRE_R5/results. The archived model and renderer are read, never modified.

## Next gate
Obtain at least front, side, and rear views of the same character under consistent geometry and calibrated cameras; distinguish artist-inferred views from independent evidence. Test silhouette noise and camera calibration uncertainty, refine part-aware geometry, recover concavities with depth or photometric data, then validate skinning and animation in a real game engine. Keep historical measurements and new independent results separate.
