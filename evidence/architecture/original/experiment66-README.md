# Leonardo Genesis V1.2 / Experiment 66 — Desert Courtyard

Code-only architectural visualization, recovered from the Experiment 65 archive. A simplified control and two successive detailed designs are authored in Python. The final design adds rooftop terrace, detailed furniture, facade frames, 216 palm leaflets and a refined mineral finish. The model is a stylized game diorama, not a construction-ready architectural plan.

## Reproduce
Python 3.11+, dependencies in requirements.txt. From this directory:

```sh
python -m pip install -r requirements.txt
python design.py
python run.py
```

`run.py` builds both designs with the inherited geometry and PBR baker, exports GLB, renders three common cameras, tests a matched-geometry shadow ablation, supersamples the hero image and produces eight direction sprites. It writes outputs into the existing outputs folder. Run in a fresh copy if preserving packaged results. Linux resource measurement and font discovery are environment-specific; Windows not tested. `design_candidate_a.py` and `candidate_a/materials.py` retain the first design and material code; to reproduce candidate A, copy them over design.py and transport/materials.py in a separate working copy. The original Experiment 65 archive is unchanged.

## New reusable code
- `design.py`: declarative architectural assembly, convex fin leaflets, rods and reusable material palette.
- `architecture_render.py`: world-space directional lighting, PCF shadow maps and three-direction approximate hemisphere visibility, with matched geometry shadow-off control. No physical path tracing or actual transmission; glass and water are opaque proxies with approximate reflection. The shadow renderer is a separate adapter, not a replacement for all of genesis.py.
- `transport/materials.py`: mineral, pool mosaic, ripple, bark, leaf, fabric, glazing and aluminum textures.

## Evidence and limitations
`metrics.json` contains measured counts, runtime, peak RSS, exact geometry baking checks and determinism. `hashes_first.txt` and `determinism.log` compare 114 generated PNG/GLB files across two processes. `comparison.png` compares simplified and detailed geometry at common camera and framing, plus shadow-off and shadow-on detail; `refinement.png` compares design iterations with a slightly different framing extent because the palm crown is larger. Candidate A is retained as source, hero, comparison and metrics, not a separate GLB. All assets and textures are code-generated. No independent artistic preference, external game-engine import, photorealistic transmission, full interiors, structural engineering, physical pool depth or collision validation. Model parts can intersect by design. Shadow mapping can alias and the ambient visibility approximation is not global illumination. No paid services or deployments.
