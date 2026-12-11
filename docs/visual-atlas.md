# Architecture visual atlas and source inventory

Four original-derived previews are committed below. These small WebP files are resized and compressed versions of archived project figures, not replacement renders. Full-resolution versions and the five native GLBs are stored in the independently verified architecture supplement, outside the current Git tree.

## Recessed swimming pool: geometry

![R02-B original basin inspection, reduced preview](../figures/architecture-previews/pool-inspection.webp)

R02-B actual closed basin solids, walls and submerged steps. The original inspection hides water and surrounding meshes. [Inspectable basin mesh](../models/architecture/r02b-basin-subset.obj) · [Original construction report](../evidence/architecture/original/R02B_REPORT.md).

## Swimming pool: optical regression and correction

![R06 original matched pool optics comparison, reduced preview](../figures/architecture-previews/pool-optics.webp)

Matched control and experimental optical variants. The original figure is 1584 × 357 pixels; consult the source-resolution figure for detail. [R06 report](../evidence/architecture/original/R06_REPORT.md) · [Raw metrics](../evidence/architecture/original/r06-render_metrics.json).

## AZUR building: daytime and nighttime

| Daytime | Nighttime |
|---|---|
| ![Daytime original screenshot preview](../figures/architecture-previews/azur-day.webp) | ![Nighttime original screenshot preview](../figures/architecture-previews/azur-night.webp) |

[Original offline interactive HTML](../examples/architecture/azur/AZUR_Interactive_Real_Estate.html). These are software-rendered views, not evidence of live hardware WebGL.

## Full-resolution figure register

The downloadable offline `Genesis_Architecture_Visual_Atlas.html` was generated from the exact supplement. All 20 embedded original figure hashes match their archive members. It is delivered separately, not hosted by this repository. The full original image and GLB paths below refer to files inside the supplement; import them into Git using the [verified import instructions](architecture-asset-import.md).

| Original figure in supplement | Dimensions |
|---|---:|
| `r02b-pool-inspection.png` | 1560 × 715 |
| `r02b-comparison-terrace.jpg` | 1300 × 431 |
| `r02b-comparison-interior.jpg` | 1300 × 431 |
| `r02b-stair_detail.webp` | 650 × 393 |
| `r03-comparison-terrace.jpg` | 1324 × 455 |
| `r04-comparison-terrace.jpg` | 1300 × 428 |
| `r05-comparison-terrace.jpg` | 1950 × 450 |
| `r05-comparison-interior.jpg` | 1950 × 450 |
| `r06-study-pool.jpg` | 1584 × 357 |
| `r06-final-pool.jpg` | 1052 × 357 |
| `r06-final-terrace.jpg` | 1052 × 357 |
| `r06-final-interior.jpg` | 1052 × 357 |
| `r07-comparison-terrace.jpg` | 1052 × 353 |
| `p01-software-night.png` | 999 × 685 |
| `p01-software-hero.png` | 999 × 685 |
| `azur-day-hero.png` | 1440 × 875 |
| `azur-night-hero.png` | 1440 × 875 |
| `experiment66-comparison.png` | 1504 × 574 |
| `experiment66-refinement.png` | 1320 × 736 |
| `experiment66-hero_studio.png` | 768 × 768 |

| Original native model | GLTF meshes | Images |
|---|---:|---:|
| `r02b-meridian.glb` | 433 | 0 |
| `r06-meridian.glb` | 433 | 24 |
| `r07-meridian.glb` | 509 | 27 |
| `p01-meridian.glb` | 433 | 24 |
| `experiment66-villa.glb` | 17 | 51 |

[Machine-readable inventory](../evidence/architecture/visual-inventory.json) includes original SHA-256 digests, preview hashes, exact file sizes and verification scopes. The supplement CRC and all 64 indexed member hashes passed re-verification on 2026-12-11. Five GLB headers and JSON chunks parsed; that is not new engine rendering or animation validation. The separate offline atlas verifies exact image payload identity. No full-size native binary upload is claimed.
