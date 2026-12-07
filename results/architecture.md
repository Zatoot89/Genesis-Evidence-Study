# Architecture descriptive results

Separate from the original generated results table. Values from the archived reports and R06 JSON, not new render runs.

| Metric | Control | Candidate | Interpretation |
|---|---:|---:|---|
| R02-B whole scene triangles | 76,152 | 92,504 | +21.5%; extra geometry is not a quality score |
| R03 roof RMS (mm) | 1.033 | 0.263 | −74.5% vs older budget |
| R03 equal-budget roof RMS (mm) | 0.268 | 0.263 | −1.9% vs uniform |
| R03 equal-budget max error (mm) | 0.959 | 1.138 | +18.7% worse |
| R03 radial drip sagitta (mm) | 1.713 | 0.477 | −72.2%; cross-section only |
| R04 GLB bytes | 1,591,496 | 12,375,656 | 7.78× larger |
| R05 terrace median luminance | 0.10959234 | 0.12410272 | +13.2% |
| R05 interior median luminance | 0.05746102 | 0.06658484 | +15.9%; still dark |
| R06 pool ROI control → first | 0.12313224 | 0.04022105 | -67.3% |
| R06 pool ROI control → refined | 0.12313224 | 0.14681391 | +19.2% |
| R07 triangle count | 103,736 | 276,468 | 2.67×; no aesthetic inference |
| Experiment 66 exact files | 114 expected | 114 matched | Cross-process reproducibility |

See [architecture study](../docs/architecture.md) for limitations and experimental controls.
