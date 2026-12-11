# Historical archive inventory and publication boundary

Eight historical recovery packages were inspected on 2026-12-10. ZIP CRC checks passed for all eight, and 315 payloads stored under hash-derived filenames matched their SHA-256 names. The eight manifests index 42 release records. This is an inventory and partial integrity check, not 42 full restorations.

| Package | Release records | Required retained anchors |
|---|---:|---|
| Genesis_RC21_RC31_Historical_Research.zip | 7 | RC32 + RC35 |
| Leonardo_Genesis_Architecture_R01_R05_Historical_Research.zip | 6 | R06 + R07 |
| Leonardo_Genesis_Early_Master_Historical_Research.zip | 3 | Q40 master + Q36 R7 |
| Leonardo_Genesis_Q34_Historical_Research.zip | 6 | Q40 master + Q36 R7 |
| Leonardo_Genesis_Q35_Q36_Historical_Research.zip | 6 | Q40 master + Q36 R7 |
| Leonardo_Genesis_Q37_Q40_Historical_Research.zip | 6 | Q44 + Q36 R7 + Q40 master |
| Leonardo_Genesis_Q43_V3_Q40_Historical_Recovery.zip | 2 | Q44 + Q36 R7 + Q40 master |
| Leonardo_Genesis_V2_8_Historical_Research.zip | 6 | Q40 master + Q36 R7 |

See [machine-readable archive inventory](../evidence/recovered/archive-lineage.json) for archive hashes. Historical restore scripts require original anchor archives. Do not delete them. Reconstructed member bytes are distinct from the original compressed ZIP bytes. The earlier architecture audit verified 753 historical member records, whereas this pass only checks the package-level inventory and hash-named payloads.

## Publication status

| Area | Repository state |
|---|---|
| Dragon | Original compressed GLB parts, reconstruction script, source and cinematic exhibits |
| Architecture | Case study, quantitative figures, pool basin subset, AZUR HTML, original reports and algorithm excerpts |
| Architecture full assets | Five complete original GLBs and 20 full-size visual figures recovered in verified external supplement; not yet in Git |
| Turtle | R4–R6, portrait/illustration, MICA and KION evidence; original later mesh/animation assets incomplete |
| Surface research | Original normal, implicit union, simplification and reference-mesh records; native nozzle GLB raw-byte access denied |
| AKHET / civilization | P07 report, P15 LOD source, P16 skill; full P15 raw-byte access denied |
| Education | Selected verified figure, benchmark and lesson reports |
| Remaining historical masters | Archive inventory only; full reconstruction pending access and privacy/rights review |
| AI-model evaluation | Optional prospective study, 0/60 live trials |

The GitHub connection cannot directly consume the locally recovered binary files, and direct Git network access in this environment failed. Use the [verified architecture import procedure](architecture-asset-import.md) from a local authenticated Git checkout. Private project archives and evaluation keys must not be added to this public repository. Before public release, review asset rights and licensing, native file content and publication scope. No license for unrecovered or third-party assets is inferred.

## Publication pass — 2026-12-11

The architecture supplement was reverified (64/64 indexed hashes; ZIP CRC pass); its 20 figures passed image verification and all five GLB headers and JSON chunks parsed. Four original-derived previews were committed with Git blob SHA matching the local re-encoding. The [visual atlas](visual-atlas.md) indexes every original full-size exhibit and GLB; originals remain outside Git. AKHET P11 architectural assembly, organic sculpting and periodic sandstone texture source modules were recovered as text. Raw materialization of P07/P13/P14 archives, native AKHET GLB and construction GIF was denied; no claim of restored animation, full P15 or P16 parity. The [quadruped v0.6 report](quadruped-lod.md) is recovered; original binaries remain pending. Rights review for public distribution remains open; no license granted here. Independent model trials are optional future work.
