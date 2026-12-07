# MICA 04 | Turtle-to-3D Genesis pilot

A new mechanical character independent of the earlier number-4 Turtle character. Python Turtle path navigation records 85 front contours. SVG and PNG replay the same paths that the 3D builder consumes. The builder is not given the reference PNG. It uses declared roles for beveling/cross-sections and 15 explicit joint pivots. Twelve rear details are a designed depth prior, not information recovered from a front view. Materials, rigid part weighting, and a keyed greeting clip are exported to a real glTF binary.

## Open first

- `out/MICA_Robot.glb`: main animated asset. In Godot, import the GLB and play `Greeting_Wave` on the imported AnimationPlayer. This is a 2-second gesture, not a walk cycle.
- `out/MICA_Robot.blend`: editable rig and contour-built model.
- `out/MICA_From_Turtle_To_3D.png`: drawing and same model from multiple sides.
- `out/MICA_Greeting_Wave.gif`: Blender-rendered samples from the authored clip.
- `out/validation.json`: SHA-256, mesh data, runtime motion and loop results.
- `wide/MICA_Robot.glb`: proof that a changed Turtle outline changes the actual imported geometry, not just the screenshot.

## Rebuild

Tested with Blender 4.3.2, Python 3 with Pillow and its standard Turtle module, and Godot 4.7.2. From the extracted folder, with `blender` and `godot` available on PATH:

```sh
python draw_turtle.py out
python draw_turtle.py wide --wide
blender -b -t 4 --python-exit-code 3 -P build_blender.py -- "$PWD/out"
blender -b -t 4 --python-exit-code 3 -P build_blender.py -- "$PWD/wide" --no-render
godot --headless --path godot --script probe.gd -- "$PWD/out/MICA_Robot.glb" Greeting_Wave > out/godot_import.txt
godot --headless --path godot --script probe.gd -- "$PWD/out/MICA_Robot.glb" NoSuchClip > out/godot_missing_clip.txt
# The second Godot command is expected to return 1.
python validate.py
python presentation.py
```

## Acceptance and limits

- Export: 27,900 triangles, one 15-bone skeleton, 97 weighted components; the audited component meshes are closed. This does not prove all components are mutually non-intersecting or establish a mobile draw-call budget.
- Godot: imported the clip and animated the joints; sampled start/end bone transforms matched and a missing clip was rejected. This was a headless evaluation, not in-game visual or frame-time certification.
- Geometry provenance: changing only the design width input produced a measured exported head width of 0.76 m → 0.88 m via the same converter.
- Generalization remains open: independently authored sketches have not been tested. The format requires named outlines, depth roles, and pivots, and has no automatic free-form sketch segmentation or soft skinning.
