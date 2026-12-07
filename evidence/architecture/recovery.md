# Architecture evidence recovery — 2026-12-07

Recovered R06 and R07 anchor ZIPs and R01–R05 historical delta archive. Both anchors matched the exact SHA-256 in the restoration manifest. All 753 original member records across six historical releases were verified by size and SHA-256 against anchor/delta sources. All five selected source ZIPs passed ZIP CRC checks. This is archive verification, not rerunning the historical renderers.

| Archive | SHA-256 |
|---|---|
| Leonardo_Genesis_Architecture_Study_R06.zip | 2e6fd14aa59922bf9c651bf05bd9b63001385006b7df150afc9c08aea4f44ef8 |
| Leonardo_Genesis_Architecture_Study_R07.zip | af7c03510e82df40c7c365b5c8ac6e1e1ca5766117f2bbe3750efe68e56c709c |
| Leonardo_Genesis_Architecture_R01_R05_Historical_Research.zip | 36ca388a1bb797aa42e6da8f2272f96e220fc100ed3637d09465c26b341d5895 |
| AZUR_Genesis_Real_Estate.zip | 7171f3f89b49ca957f876d07aeacc3d36f7272163f41a33130b85b92a846939a |
| Leonardo_Genesis_V12_Experiment66_Architecture.zip | e035ce3cd6f81279569b4df95237c24a10f05a046f8b30515f92d424de9d6907 |
| AUREON_Practical_Validation_P01.zip | a1b5420415a03a3d298b7515c73f26c3f983c9a366a164e0fc15c8b18d704c58 |

## Recovered native models (separate supplement; not yet committed here)

| Intended repository path | Bytes | SHA-256 |
|---|---:|---|
| models/architecture/r02b-meridian.glb | 1397228 | ae4c066dbb127bdbe57d2b1000e01762e1b30f4c610d9ccee4956702cb9ca616 |
| models/architecture/r06-meridian.glb | 12375656 | 6f90b78f6905ba127b90bf86c0f0cefa0def43c68aa24ce21ae5d8c8e29ccff5 |
| models/architecture/r07-meridian.glb | 20292868 | 8c8a0f42b7c4b576fbb84c6fb24a93367bcf044e6f05ae6b4b30b16bf048ee80 |
| models/architecture/p01-meridian.glb | 12375080 | 185311f06fa2e754a3855de4e70b55fcb8117fdaede1fd5d11586fb327e65391 |
| models/architecture/experiment66-villa.glb | 7613652 | 1058e7d7b292750bde917a67ee8aae9ea5d32b0961ca34998783368bf19ab942 |

All five GLB headers and lengths verified. The supplement contains 64 selected archive members, including 20 original figures, five native GLBs, original reports, metrics, selected geometry/lighting/optics source, and the runnable AZUR example. Each entry has a source archive, member path, size and SHA-256 in the included asset manifest. Supplement ZIP SHA-256: `888a1d40d8bede99e624a56b730eef090392135bcde2d2b9304ae959f4e285ea`. It is separate because the GitHub connector cannot directly transfer the local binary archives. No fake replacement model or broken image link is used. The repository contains a reduced original render montage plus quantitative SVGs. Import the separate ZIP into the root after reviewing its manifest, then commit the selected files. The original report text copied here via file extraction may differ in trailing whitespace from the byte-exact archive members.

Full-resolution source paths in R07: `results/r02b/pool-inspection.png`, `results/r05/comparison-terrace.jpg`, `results/r05/comparison-interior.jpg`, `results/r06/study-pool.jpg`, `results/r06/final-pool.jpg`, `results/r06/final-terrace.jpg` (under `Genesis_Architecture_Study_R07/`). AZUR original screenshots: `azure-estate/review/day-hero.png` and `azure-estate/review/night-hero.png`.

No personal records or unreviewed complete archive dumps are included.

## Directly inspectable assets added

- [Pool basin OBJ](../../models/architecture/r02b-basin-subset.obj), derived from the original R02-B GLB, not an invented replacement. [Subset validation](basin-subset-validation.json).
- [AZUR offline day/night HTML](../../examples/architecture/azur/AZUR_Interactive_Real_Estate.html), recovered source text.
- Original source excerpts: [construction](original/construction_r02b.py), [lighting](original/lighting_r05.py), [environment](original/environment_r06.py). These are component modules, not a complete standalone research runtime; use the original anchors for full builds.
