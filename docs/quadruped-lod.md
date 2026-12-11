# Cross-species quadruped and level-of-detail study (v0.6)

The recovered [original scientific QA report](../evidence/recovered/quadrupeds-v06-qa.md) records 14 historical automated checks on lion, tiger and wolf assets. These checks cover atlas bounds, eight distinct directions, actual GLB parsing, embedded images, UVs, skin influence normalization, 13 joints, four clips and trimesh scene import. Each animal body is reported as a connected watertight 55,780-triangle mesh; full species totals differ. In-place gait does not prove world-space foot locking.

| LOD | Unique triangles | GLB bytes | Full-image SSIM |
|---|---:|---:|---:|
| High | 407,492 | 13,057,876 | 1.000000 |
| Medium | 223,932 | 6,848,748 | 0.966827 |
| Low | 153,332 | 4,992,348 | 0.949240 |

![Archived quadruped LOD comparisons](../figures/quadruped-lod.svg)

The medium option reduced unique triangles by 45.05% and GLB bytes by 47.55%, and was retained for atlas previews. The low option reduced unique triangles by 62.37%. SSIM is measured at the same seed and 512 px camera/lighting, includes background, and is not independent human aesthetic acceptance. Triangle counts exclude instance multiplication. Browser and Godot runtime were not verified. No frame-rate improvement is inferred.

The PBR test preserved a useful negative result: mean display luma on common opaque pixels fell from 85.27 to 64.00 and the direct-light appearance was judged darker; it was not promoted. This complements the architecture illumination research. More complete light transport and species-specific anatomy were not established.

This is a newly catalogued historical report, not a newly executed model build. Original v0.6 binary assets have not been recovered in this public pass.
