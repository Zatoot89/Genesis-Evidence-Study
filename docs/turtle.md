# Turtle's contribution to Genesis

Turtle made a meaningful engineering contribution. It gave Genesis editable drawing commands, a way to compare revisions numerically, and contours that a 3D builder could reuse. Evidence of improvement varies by experiment.

| Experiment | Evidence | Boundary |
|---|---|---|
| Leonardo Turtle V15 → V16 | Full-image MAE fell **5.680 → 4.305** (24.2%), SSIM rose **0.7479 → 0.8031**, and mark count rose **24,472 → 24,955** (2.0%). Coarse overlap tuning was rejected before the regional and residual-guided refinements. | The reference was an AI-generated portrait proxy. The full V15-to-V16 gain includes several changes. Against the recorded fine-overlap candidate, the final variant's full MAE fell only about 0.9%. |
| GVRE R4 front appearance | Foreground MAE fell **19.435 → 16.193** (16.7%), while silhouette IoU held at **0.958**. The selected mesh used **10,532** extra triangles. | Same-reference candidate selection. Varying depth changed side width from **112 to 233 px** while preserving front silhouette IoU. Six hand and three facial variants failed the joint appearance criterion. |
| GVRE R12.2 editable tracing | On the character at tolerance 6, the gradient backend used **32.8% fewer rectangles**, **8.5% fewer SVG bytes**, and **15.2% lower masked MAE**. The shield showed no gain. | Results are reported in the source notes. Two known subjects, with the Turtle-derived planner rendered via CairoSVG. |
| MICA robot | A width-only contour change moved exported head width **0.76 → 0.88 m** at **27,900 triangles** in both variants. Godot played the greeting and rejected a missing clip. | A direct input perturbation verifies geometric control for this authored design. The builder uses explicit depth roles and joint pivots. |
| KION lion | A shape-specific converter consumed annotated contours and exported a skinned walk-in-place clip. Godot observed motion and rejected a missing clip. | The lion used a different builder from MICA. The probe checks import and sampled joints. World-space planted-foot contact and gameplay appearance were untested. |
| Turtle rig bridge | **10/10** checks passed for the exported idle and wave, including weights and rest-loop checks. | CPU evaluation of exported tracks. The MICA and KION runs have their own Godot probes. |

## The part to carry forward

Keep Turtle paths as an editable source wherever authors can supply named contours. For 2D, measure fidelity and output complexity together and choose the rendering backend by image type. For 3D, require additional views or explicit depth priors, then perturb a known contour and check the exported geometry. Test the rig and clip in the target runtime with a negative control.

The observed gains are practically meaningful on the recorded examples. Statistical significance across new subjects, visual preference and broad model uplift remain unmeasured. A fair follow-up would freeze stroke or triangle budgets, give models the same unseen references and measure how often the contour workflow yields a usable first pass.

Sources and exact records are listed in the [evidence catalog](../evidence/README.md). Derived figures are in the [results table](../results/summary.md).

## Original project figures

![MICA front contour drawing and rendered robot from multiple angles](../figures/mica-contour-to-3d.png)

*MICA's authored front contours and exported robot. The rear details were supplied by the builder.*

![KION front and side construction guides and multiple renders of the lion](../figures/kion-contour-to-3d.png)

*KION's drawing guides and generated lion. The pictured renders illustrate the prototype. The headless test evaluated the exported animation separately.*
