# Leonardo Turtle Lab — V16 (2026-11-24)

## Integrity statement

This image was **actually drawn with Python's `turtle` module**, not assembled by pasting a reference image. The source image is read by Pillow only to choose Turtle dot colors and positions; all artwork marks are made by `turtle.dot` and an initial Turtle-filled background polygon. PostScript output from the Turtle canvas is converted to PNG using Pillow/Ghostscript. Comparison pages and heatmaps use image processing, but they are analysis reports, not the artwork.

The **comparison reference is an earlier AI-generated Mona Lisa-like portrait (a proxy)**, **not** Leonardo da Vinci's authenticated Mona Lisa. The authenticated Wikimedia source was found but downloading the image failed in this environment due to DNS. Therefore none of the measured quality scores proves faithfulness to the authentic painting.

## Reproduction

Install Python with tkinter, Pillow, NumPy, scikit-image and Ghostscript. On headless Linux also install Xvfb.

```bash
cd Leonardo_Turtle_V16
xvfb-run -a python v16_champion.py --output reproduced.png
python evaluate_v16.py
```

On Windows (with a graphical display), execute `python v16_champion.py --output reproduced.png` instead. The program outputs both `.png` and `.eps`. The deterministic stroke plan is stored separately as `quadtree_plan_483.json`. Do not use the same filename for a stroke plan and renderer output; runtime metadata is saved as `*.run.json` to avoid overwriting plans.

The recorded output `leonardo_turtle_v16.png` was independently re-rendered pixel-for-pixel identically from the champion source and saved plan.

## Measured results (RGB, 480×600 standardized evaluation)

| Region | V15 MAE | V16 MAE | V15 SSIM | V16 SSIM |
|---|---:|---:|---:|---:|
| Full | 5.679953 | 4.304981 | 0.747898 | 0.803071 |
| Face | 8.663135 | 5.755409 | 0.707098 | 0.784360 |
| Hands | 2.836610 | 2.787584 | 0.922632 | 0.923534 |
| Background | 5.963307 | 4.549981 | 0.668954 | 0.745570 |

See `metrics_v16.json` for exact computed precision. V15 drew 24,472 marks; V16 drew 24,955 (483 error-guided dots added). Measured full MAE improved approximately 24.21%; both MAE and SSIM were better, so V16 was accepted.

## Implemented change / changelog

- **V15 (verified baseline):** original code recovered; PNG reproduced pixel-for-pixel, MAE 5.67995 and SSIM 0.74790.
- **V16-A (rejected):** coarse overlap tuning from 2.8 to 2.7/3.0 made no difference at the original fine overlap.
- **V16-B (accepted):** fine overlap optimization discovered size quantization plateaus; 1.2 improved both overall metrics, while 1.0 worsened them.
- **V16-C (accepted):** region-specific dot settings were measured; not all independently useful changes combined well.
- **V16-D (accepted):** conservative quadtree residual selection used an ideal-disk estimate of stroke gain to select 483 additional real Turtle dots across image regions.
- **V16-E (verified):** champion reproduction pixel-for-pixel identical to the accepted candidate. A metadata/stroke-plan filename collision during packaging was identified and fixed, then the plan was regenerated deterministically.

## Next experiment (V17)

1. Acquire and checksum **authentic** Mona Lisa from the public-domain photograph at `https://commons.wikimedia.org/wiki/File:Mona_Lisa%2C_by_Leonardo_da_Vinci%2C_from_C2RMF.jpg` and align its crop to the reference coordinates; measure all versions under the same target and record a separate metric namespace.
2. Add a draw-footprint calibration: compare predicted disk footprint to actual Turtle dots after EPS export and LANCZOS normalization, and use measured anti-aliasing in the stroke-acceptance predictor.
3. Test multi-round residual selection (only accepting candidates that improve full-frame MAE and SSIM, and do not degrade face or hands beyond stated tolerances).
4. Explore contour-oriented strokes / directional cross-hatching around the eyes, hair, and fingers rather than adding dots to flat areas. Keep the final painting exclusively Turtle-driven.

## Research links

- Mona Lisa public-domain photograph: https://commons.wikimedia.org/wiki/File:Mona_Lisa%2C_by_Leonardo_da_Vinci%2C_from_C2RMF.jpg
- Structure-preserving stippling by priority-based error diffusion: https://graphicsinterface.org/proceedings/gi2011/gi2011-17/

The research influenced the residual-weighted prioritization idea; this project does not claim to reproduce the cited paper's algorithm.
