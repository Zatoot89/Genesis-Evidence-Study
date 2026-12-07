# Dragon cinematic and animation

[Watch the 84-frame V20 preview](../figures/dragon-v20-cinematic.webp) · [Compare matched frames](../figures/dragon-v20-comparison.webp) · [Open the V15 landing storyboard](../figures/dragon-v15-storyboard.webp)

## Results across revisions

| Revision | Recorded result | Limit |
|---|---|---|
| V14 wing articulation | Retained legacy clips and exact vertex positions and indices. Three new clips exercised partial folding and articulated wing rays. | The recorded checks cover sampled poses and model-specific wing mappings. |
| V15 landing and membrane motion | Preserved all **19** source clips and added `Landing_DampedSettle` as clip **20**. Across three sampled clips, runtime membrane correction reduced p95 edge strain by **6.0–9.8%** and maintained zero measured fixed-anchor error. | The GLB contains the baked landing. The membrane correction ran in the cinematic renderer. There was no full cloth or collision simulation. |
| V20 cinematic orchestration | The prior V19 interpolated camera violated margins at **6 of 333** samples. The V20 selected track had **0 of 333** violations and retained the original 20-clip asset. The export produced **84 preview frames at 5 fps**. | Compared with the V19 track, RMS camera and zoom acceleration increased. The recorded run covers one preset. |
| RC37 material review | The archived review used **84 frames** and **12 matched comparisons** to inspect material behavior while holding scene, geometry and camera fixed. | Treat this as an opt-in visual experiment. The evidence covers the recorded sequence and frame rate. |

The six stages are anticipation, takeoff, flight, fire, landing and walk. Use the records to compare the same stage and time. Keep camera crop, geometry changes, material changes and playback as distinct checks. The companion [griffin validation](../skills/genesis-engine/references/griffin-evidence.md) recorded 65 sampled poses and zero hits over 195 tested triangle-pair queries. That scope does not include continuous or full-body collision analysis.

## Open the original V15 model

Clone the repository or download its source archive, then run:

```sh
python scripts/restore_dragon.py dragon-v15.glb
python skills/genesis-engine/scripts/check_game_asset.py dragon-v15.glb --sha256 09229c2977626e48c0b2ab00461505c460ad020543f55af04112f64b7c1ea087 --clip Landing_DampedSettle
```

The restore script combines the packaged compressed parts and checks the complete asset's SHA-256 before writing. The GLB includes the original mesh, skin and 20 clips. Open it in a glTF-capable 3D tool for inspection. It does not package the separate cinematic camera or fire effects.

Original V15 implementation is in [the source snapshot](../artifacts/dragon/v15-source). Regenerating its comparisons also requires the V14 baseline GLB from the original V15 research archive. Original methods and archived results are in [evidence/dragon](../evidence/dragon). The repository preview is a resized WebP transcription of the original cinematic GIF. The recorded validation applies to the original render.
