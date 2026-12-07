# GVRE R12.2 — Editable 2D painting integration

## Reproduce
Python 3.11+ recommended. Install `requirements.txt` (CairoSVG requires a native Cairo library). From this directory run `python benchmark_2d.py`. It regenerates the SVGs, PNGs, comparison GIF, metrics and test summary under `results/visual2d`. No APIs, browser, GUI, or internet are needed after dependencies are installed. The recovered Turtle planner imports tkinter via turtle; on headless Linux install python3-tk if required. No Turtle screen is opened in the benchmark.

```python
from PIL import Image
from engine import reconstruct_2d
painting = reconstruct_2d(Image.open('legacy_2d/target.png'), tolerance=6, method='gradient')
painting.export_svg('character.svg')
painting.export_png('character.png')
```

## Implementation
Recovered `legacy_2d/draw_character.py` unchanged from the R3 archive's R2 directory. The original adaptive flat-tile planner is the baseline; the new backend renders both versions through CairoSVG (not the Turtle GUI). Gradient mode fits a rank-one RGB spatial plane using SVD, projects onto a common direction and quantizes the end colors. It only accepts a gradient when the predicted maximum channel error is within tolerance; otherwise it subdivides. The legacy flat range rule remains unchanged (it does not guarantee that maximum error from the mean is within tolerance). SVG consists of rectangles and linear gradients, with no embedded bitmap. This is reference-driven 2D tracing, not independent creative generation or 3D reconstruction. Both outputs preserve background pixels approximately; no foreground alpha separation is provided.

## Findings
At tolerance 6, character rectangle count 15,712 -> 10,559 (32.80% reduction), SVG size 925,807 -> 846,780 bytes (8.54% reduction), character-mask MAE 1.25825 -> 1.06671 (15.22% reduction), masked local SSIM 0.97755 -> 0.98320. At tolerance 12 the character also passes the promotion gate. The synthetic shield showed exactly identical tile counts and raster metrics in both modes: interiors already met the flat-tile rule, while hard boundaries could not be approximated by a single linear gradient. No shield promotion. The next experiment should use exact rectangular merging and/or boundary-aware paths for hard-edge art, then select the backend based on measured fidelity and complexity. Masked SSIM averages the local SSIM map within the supplied mask, so local windows can include nearby background.

## Preservation and validation
The R12.1 archive is preserved byte-for-byte under `history/`; its outer CRC passed. Recovered R3, R4 and R5 archives individually passed CRC. The original archive contains a previously documented invalid nested entry; this release does not claim every nested ZIP is valid. R4 best and R5 reproduced front images are identical in measured error against the recovered 400x400 target and mask. These are historical 3D render metrics, not comparable evidence of improved 3D reconstruction. No new 3D mesh or rig is introduced. The animation GLB and two static hybrid GLBs are byte-identical to the previous archive, and a CPU animation pose and static mesh GLB round-trip were checked. The inherited test_engine archive test path was updated for the new history layout; other inherited tests were not rerun. No new silhouette/deformation benchmarks, independent photographs, actual game engine or interactive viewer playback were tested.

Promotion gate (chosen for this experiment): fewer rectangles, masked MAE no worse than baseline +0.05 intensity units, masked SSIM no worse than baseline -0.001. SVG bytes are reported separately. Three of four complementary checks pass; the two-family improvement check fails because of the shield. Source, all eight candidates and raw metrics are retained.
