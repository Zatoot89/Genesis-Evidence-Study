# KION | Genesis Turtle-to-3D lion

A fully code-generated stylized lion, built without an imported mesh or generated images. This uses the MICA workflow (record Turtle coordinates, use them to build a mesh, rig and export, verify in Godot), with a dedicated quadruped builder rather than the robot's rigid-part converter.

- `out/KION_Lion.glb`: animated model. Import to Godot, then choose `Lion_Walk_In_Place`. No forward root motion is embedded.
- `out/KION_Lion.blend`: editable meshes, rig, keyframes and materials.
- `out/KION_Turtle_To_3D.png`: source drawings and output from multiple views.
- `out/KION_Walk.gif`: Blender visual preview from the authored clip.
- `out/validation.json`: serialized export identity, topology, pose closure and negative control.
- `out/lion_drawing.json`: Turtle contours and explicitly supplied widths, feature depths, four leg chains and tail centers. The builder reads side contours to derive the longitudinal torso and mane radii; it uses the authored face coordinates shared by the front guide. It does not recover unseen surfaces automatically from PNGs.

## Reproduce

Python 3 with Pillow, Blender 4.3.2 and Godot 4.7.2 were used. From the extracted directory:

```sh
python draw_lion.py out
blender -b -t 4 --python-exit-code 3 -P build_blender.py -- "$PWD/out"
godot --headless --path godot --script probe.gd -- "$PWD/out/KION_Lion.glb" Lion_Walk_In_Place > out/godot_walk.txt
godot --headless --path godot --script probe.gd -- "$PWD/out/KION_Lion.glb" NotAClip > out/godot_negative.txt
# The second Godot command is expected to return 1.
python package_lion.py
```

The trunk, legs and tail are joined into a single closed, smoothly skinned mesh. Face details and individual mane locks remain separate meshes; the full 84,120-triangle export is a visual prototype, not a mobile performance target. A four-phase analytic leg solver supplies paw motion. The sampled ankle poses reached their authored targets and Godot independently imported and played the skinned clip. The endpoint test compares joint transforms only; it does not prove no visible seam in the derivative or planted-foot contact in a moving controller. The animation preview shows an in-place stride, not world-space traversal.
