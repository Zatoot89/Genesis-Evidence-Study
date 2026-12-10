# Genesis × Turtle R6 — Semantic surfaces and attachment-aware assembly

## Decision
R4 remains the character champion. R6 is a synthetic geometry research module, not a visual upgrade to the original reference. R4's saved render was reproduced exactly. Three components (head and both arms) were reconstructed from isolated masks generated from R4 with depth multiplied by 1.24. These masks expose hidden parts and are oracle inputs, not output of automatic segmentation. The remaining 18 components were initially unchanged. Two and eight training views were tested, with four separate held-out azimuths. The original single front image is not a depth ground truth.

Eight views raised mean held-out component IoU from 0.80599 (prior) to 0.98205; mean symmetric nearest surface-sample distance dropped from 0.06035 to 0.01568 model units (12,000 samples on each surface). All six reconstructed component meshes were watertight. Two views performed worse on average than the prior. Independent replacement led to severe occlusion (head hides eyes, collar and jacket). Foreground MAE against the original Turtle reference rose from 16.19335 to 23.87865. The model round-trip render was exact. Do not promote.

## Attachment-aware ablation
The median depth ratio measured on the three reconstructed meshes was 1.2433565, versus known synthetic 1.24 (0.271% relative error). A shared depth transform on the original full assembly preserved attachments and achieved 0.9985165 mean held-out full-character silhouette IoU against the synthetic target. Combining the shared transform with semantic hull replacements and inverse-depth nearest vertex color transfer achieved 0.9920515; foreground MAE against the actual front target was 16.39144, still worse than R4. Shared fit alone was 16.27536. No candidate promoted. The global depth prior matches the target generator, so this is not independent generalization. No raster images were embedded. No new skin rig or external engine playback tested.

## Reproduce
Extract this ZIP into a directory. Extract the included `Genesis_Turtle_R5_Complete.zip` in that directory, then the nested `Genesis_Turtle_R4_Complete.zip` and then `Genesis_Turtle_R3_Complete.zip` (all into same directory). Sibling folders GVRE_R3, GVRE_R4, GVRE_R5, GVRE_R6 should exist. Install dependencies from GVRE_R5/requirements.txt in an environment supporting VTK offscreen rendering. Run `python GVRE_R6/r6.py`, then `python GVRE_R6/assembly.py`. Historical inputs remain untouched. R6 outputs are stored under results. Raw metrics, GLBs and comparisons included. Exact cross-platform reproducibility is not guaranteed; tested here with current installed dependencies.

## Next
Use visible semantic masks with explicit occlusion uncertainty rather than oracle isolated masks. Add attachment constraints and local depth alignment, then genuine skin-weighted rigging on preserved R4. Acquire independent side/rear views to establish actual reconstruction accuracy.
