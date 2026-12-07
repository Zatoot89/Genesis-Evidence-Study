{
  "asset_sha256": "080365cc7ea46993a9697a1e2c6e5efaeec5c0120e05bd4baeb2b4f795edad08",
  "geometry_skin_hash": "e29c02a385312c637bc389984186e930c4b6650d310ed281f076ba97d9e9a5c9",
  "mesh": {
    "vertices": 115086,
    "triangles": 227160,
    "joints": 23,
    "mesh_parts": 40,
    "weight_max_error": 1.1920928955078125e-07
  },
  "gates": {
    "all_declared_groups_found": true,
    "expected_clips_present": true,
    "finite_geometry": true,
    "valid_face_indices": true,
    "finite_motion": true,
    "skin_weight_normalization": true,
    "skin_indices_valid": true,
    "single_connected_watertight_main_skin": true,
    "loop_endpoint_continuity": true,
    "ground_penetration_under_tolerance": true,
    "selected_pairs_collision_free": true,
    "jaw_articulation": true
  },
  "sampled_poses": 65,
  "triangle_pair_queries": 195,
  "triangle_pair_hits": 0,
  "clips": {
    "Idle": {
      "duration_s": 3.0,
      "keyframes": 61,
      "sampled_poses": 13,
      "loop_error": 0.0,
      "finite": true,
      "min_mesh_z": 0.01935034990310669,
      "edge_strain_p95": 0.022549916263229164,
      "collision_hits": []
    },
    "Walk": {
      "duration_s": 1.7999999523162842,
      "keyframes": 61,
      "sampled_poses": 13,
      "loop_error": 0.0,
      "finite": true,
      "min_mesh_z": 0.01935034990310669,
      "edge_strain_p95": 0.03158309167662571,
      "collision_hits": [],
      "stance_pivot_vertical_max_error": 0.0022267282009124645
    },
    "Fly": {
      "duration_s": 1.350000023841858,
      "keyframes": 61,
      "sampled_poses": 13,
      "loop_error": 0.0,
      "finite": true,
      "min_mesh_z": 1.3414841193720293,
      "edge_strain_p95": 0.0823006274457535,
      "collision_hits": [],
      "feather_surface_area_range_model_units_squared": [
        38.27106603672415,
        39.750957396501356
      ],
      "summed_horizontal_triangle_projection_range_model_units_squared": [
        26.848190836554814,
        35.93000575217053
      ]
    },
    "Glide": {
      "duration_s": 2.4000000953674316,
      "keyframes": 61,
      "sampled_poses": 13,
      "loop_error": 0.0,
      "finite": true,
      "min_mesh_z": 1.7743502698807727,
      "edge_strain_p95": 0.06538726507427778,
      "collision_hits": [],
      "feather_surface_area_range_model_units_squared": [
        38.72252678460267,
        39.118772416306726
      ],
      "summed_horizontal_triangle_projection_range_model_units_squared": [
        35.2636513457172,
        35.63339746208494
      ]
    },
    "Call": {
      "duration_s": 1.600000023841858,
      "keyframes": 61,
      "sampled_poses": 13,
      "loop_error": 0.0,
      "finite": true,
      "min_mesh_z": 0.01935034990310669,
      "edge_strain_p95": 0.022549917924687468,
      "collision_hits": [],
      "jaw_open_angle_deg": 22.9183111389462
    }
  },
  "limitations": [
    "Only 13 keyframes per clip, 3 collision pairs; not continuous or full-body collision analysis.",
    "Feather area includes both sides and overlap, not aerodynamic effective area. No lift claim.",
    "In-place walk; vertical joint tracking is not actual planted-foot sliding.",
    "No reference-quality similarity test or external game-engine playback."
  ]
}
