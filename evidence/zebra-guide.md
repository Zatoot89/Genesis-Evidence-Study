# Build a plains zebra in Blender
## A Genesis guide for the next animal asset

**Brief.** Create an adult plains zebra (*Equus quagga*) in a relaxed standing pose, with an editable Blender master and a portable GLB for Godot. Use metres, +X forward and +Z up in Blender. The target is a desktop asset that reads well at gameplay distance and holds up in a portrait. Treat the steps below as a production brief. The elephant supplied the workflow. The zebra still needs its own visual and motion tests.

### 1. Choose one animal to guide the build

Collect licensed or otherwise permitted profile, front, rear and three-quarter references. Pick one clear profile as the proportion master. Prefer photographs of the same individual for both sides. If the far side is undocumented, design it and record that choice. Plains zebra stripe patterns vary between individuals and populations, including across the belly and legs. Follow the chosen reference consistently.

On the profile, mark the poll behind the ears, muzzle tip, withers, shoulder point, elbow, front knee (carpus), fetlock, hoof, hip, stifle and hock. Record their horizontal and vertical positions as fractions of shoulder height. For a provisional 1.30 m shoulder height, a landmark 0.40 shoulder-heights above ground starts at 0.52 m. Use front and rear views to set chest width, pelvic width and hoof spacing. A profile alone cannot supply these depths.

### 2. Build a silhouette that reads in clay

In Blender Python, describe the torso with cross-sections at the pelvis, widest barrel, girth behind the elbow, shoulder and base of the neck. Give each station its own width, upper height and lower height. Connect neighboring rings with quads and preview with one level of subdivision. Lift the neck out of the shoulders and taper the skull into the muzzle. Place the ears, upright mane, hooves and tail tuft early because they change the outline.

Render a small flat-gray profile and three-quarter view with an orthographic camera. Overlay the profile landmarks at matching scale. Check whether the muzzle projects far enough, the neck joins the withers cleanly and the legs carry the barrel at the right height. Correct the cage before painting stripes. Keep these cameras fixed for later comparisons.

### 3. Put the edge loops where the zebra bends

| Region | Construction | Inspection |
| --- | --- | --- |
| Shoulder and hip | Open four windows in the torso cage. Bridge their perimeters into the limb roots. Carry the outer loops over the shoulder and haunch. | Raise one limb. Look for a pinched armpit, a collapsing hip or a visible attachment seam. |
| Foreleg | Shape elbow, carpus, cannon, fetlock, pastern and hoof as distinct changes in direction. Add a ring at each bend and support rings on either side. | Flex the carpus while viewing the silhouette from the side. The long cannon should keep its shape. |
| Hind leg | Place the stifle forward and the hock behind it. Shape the hock point in profile and taper down to the fetlock. | Lift the hoof forward. The stifle and hock should remain distinguishable throughout the bend. |
| Head | Build concentric eyelid loops, inset nostrils with real depth and a short resting lip crease. | Check the mouth at eye level and from below. A long dark crease that rises into the cheek can read as a smile. |
| Ears, mane and tail | Give ears a thin back and a supported rim. Start with few edges near the ear base and add more toward the outline. Shape the mane crest as a continuous mass before adding tufts. | Rotate the ears and backlight the silhouette. Inspect the wireframe for crowded vertices or gaps. |

Keep broad faces on the barrel. Add geometry where it changes the outline, supports deformation or resolves a facial opening. Triangulate an export copy after subdivision. Inspect diagonal directions in the bent mesh. The elephant’s triangle count and density ratio were measurements of that animal, not targets for the zebra.

### 4. Lay out the stripes on the finished volume

1. Unwrap the body after the major proportions settle. Put UV seams on discreet surfaces such as the inner legs. Apply a numbered checker and inspect the muzzle, shoulder and hindquarters for stretching.
2. On a neutral coat, sketch a few stripe **centerlines** directly in 3D using texture paint or surface-projected curves. Mark the forehead pattern, the neck-to-shoulder transition, several barrel bands and the change of direction across the haunch. Orbit after each group to see where each line ends or joins another.
3. Fill the spaces between these guides. Vary width, spacing, taper and occasional branching according to the reference. For procedural generation, store separate left- and right-side guides with explicit endpoints at shared boundaries. Bake the result into a UV base-color image so the pattern stays attached to the skin during motion.
4. Use slightly warm off-white and dark charcoal as starting colors. Tune them together under neutral light. Keep fine coat texture separate from stripe pigment. Check the pattern again at the intended gameplay distance, where narrow stripes can flicker.
5. Inspect the spine, belly, shoulder-to-leg junction and crest of the mane. An unintended half-stripe ending exactly at a UV seam is a paint or projection defect. Correct the shared boundary in 3D and rebake. If an ending is visible in the animal reference, preserve it.

### 5. Rig and test a few demanding poses

Build a root, pelvis, spine, neck and head chain, then ear, tail and separate limb chains. Use hoof targets for planted poses. Paint broad weight transitions over the shoulder and hip, narrower ones across the lower leg, and keep each hoof rigid. Export a short inspection clip from neutral to a foreleg lift, hind-leg flex and head turn, then back to neutral. Check the evaluated skin vertices on the exported asset.

For a walk, animate and label stance intervals separately. Measure each planted hoof in world space **with forward character travel included**. Report maximum horizontal slide and vertical clearance in centimetres. Set a tolerance appropriate to the camera and scale before accepting the walk. A passing bend clip alone establishes no walking result.

### 6. Accept the exported asset

| Check | PASS evidence |
| --- | --- |
| Form | Matched clay renders from front, profile, rear and three-quarter views. Recorded landmark deviations reviewed against the reference. |
| Topology | Exported wireframe and close-ups of carpus, hock, eyelid and ear. Main skin is connected and closed. Zero unintended open edges or zero-area triangles. |
| Coat | Both sides, spine and belly inspected at rest and in a bend. No accidental seam breaks, texture sliding or visible flicker at the target camera distance. |
| Motion | Pose comparison shows preserved joint shapes, rigid hooves and return to neutral. Record the walk independently if one is delivered. |
| Handoff | Reopen the packed Blender file. Import the actual GLB into Godot. Confirm dimensions, embedded textures and clip playback. Record the GLB hash and measured triangle count. |

Deliver the Blender master, GLB, Python generator, stripe guides, shaded and wireframe views, and a PASS/FAIL/UNTESTED report. For the **first review**, deliver just the clay profile, three-quarter view and one flexed hind leg. That is the cheapest point to catch a wrong backline or misplaced hock.

### Species reference

San Diego Zoo Wildlife Alliance, [Plains zebra physical characteristics](https://ielc.libguides.com/sdzg/factsheets/plains_zebra/characteristics).
