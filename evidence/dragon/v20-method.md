# Leonardo Genesis V20 — bounded one-prompt prototype

Start with `SKILL.md`. Existing V19 files and source assets are preserved, except the updated skill entry point (saved as `SKILL_V19.md`). The legacy directory name `Genesis_V16` is retained for reproducible relative paths.

## Reproduce
Use Python 3.13, the pinned `REQUIREMENTS_V19.txt`, Linux DejaVu fonts and working VTK offscreen rendering. Run from this directory:

```
python -m pip install -r REQUIREMENTS_V19.txt
python test_v20.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python genesis_v20.py 'Create a cinematic of the original dragon taking off, flying, breathing fire, landing and walking' --out reproduced_v20
python audit_v20.py /path/to/Genesis_V19_Adaptive_Quality.zip reproduced_v20
```
The original run took roughly two minutes in the tested runtime; this is a recorded benchmark, not a performance guarantee. Run inherited validation scripts in a disposable copy to avoid overwriting historical reports. V17's matched-render test uses historical logs. The audit compares archived scene pixels, not text overlays.

## Results
`run_v20/validation_v20.json` records the measured camera metrics and all candidate gates. The saved V19 track violates the safety margins at six of 333 20 Hz samples. The selected dense candidate passes all inherited V18-relative camera gates and eliminates the six violations. Relative to the now-unsafe interpolated V19 track, RMS camera acceleration and RMS zoom acceleration increase; this is a documented safety-first trade-off. It is not a globally superior camera. `run_v20/cinematic_v20.gif` is an 84-frame actual model preview at 5 fps, and `comparison_v20.png` in that directory compares six matched poses. All preview frames decode. The original dragon and its 20 clips are byte-identical to V19. The first timed-out run is retained as incomplete evidence, not a pass.

## Scope
The runtime only registers the original dragon preset. The skill is an agent workflow and adapter contract, not an independently universal generator. No external research, Codex runtime discovery, other subjects, continuous-time coverage, feature-film visuals or high-frame-rate export have been certified. Do not use this release to claim universal generation or film-quality parity.
