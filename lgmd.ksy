meta:
  id: lgmd
  file-extension: bin
  endian: le

seq:
  - id: magic
    contents: LGMD
  - id: version
    type: u4
  - id: name
    type: str
    size: 8
    terminator: 0
    encoding: ASCII
  - id: sphere_rad
    type: f4
  - id: max_poly_rad
    type: f4
  - id: bbox_max
    type: f4
    repeat: expr
    repeat-expr: 3
  - id: bbox_min
    type: f4
    repeat: expr
    repeat-expr: 3
  - id: parent_cen
    type: f4
    repeat: expr
    repeat-expr: 3
  - id: num_pgons
    type: u2
  - id: num_verts
    type: u2
  - id: num_parms
    type: u2
  - id: num_mats
    type: u1
  - id: num_vcalls
    type: u1
  - id: num_vhots
    type: u1
  - id: num_objs
    type: u1
  - id: offset_objs
    type: u4
  - id: offset_mats
    type: u4
  - id: offset_uvs
    type: u4
  - id: offset_vhots
    type: u4
  - id: offset_verts
    type: u4
  - id: offset_lights
    type: u4
  - id: offset_norms
    type: u4
  - id: offset_pgons
    type: u4
  - id: offset_nodes
    type: u4
  - id: model_size
    type: u4
  - id: mat_flags
    type: s4
    if: version == 4
  - id: offset_mat_extra
    type: s4
    if: version == 4
  - id: size_mat_extra
    type: s4
    if: version == 4

instances:
  objs:
    pos: offset_objs
    size: offset_mats - offset_objs
    type: subobjects(num_objs)
  materials:
    pos: offset_mats
    type: materials(num_mats)
    size: offset_uvs - offset_mats
  uvs:
    pos: offset_uvs
    type: uvs
    size: offset_vhots - offset_uvs
  vertices:
    pos: offset_verts
    type: vertices(num_verts)
    size: offset_lights - offset_verts
  lights:
    pos: offset_lights
    type: lights(num_verts)
    size: offset_norms - offset_lights
  normals:
    pos: offset_norms
    type: normals
    size: offset_pgons - offset_norms
  polygons:
    pos: offset_pgons
    type: polygons(num_pgons)
    size: offset_nodes - offset_pgons
  nodes:
    pos: offset_nodes
    type: nodes(num_pgons)
    size: model_size - offset_nodes
types:
  nodes:
    params:
      - id: num_pgons
        type: u1
    seq:
      - id: nodes
        type: u2
        repeat: expr
        repeat-expr: num_pgons
  polygons:
    params:
      - id: num_pgons
        type: u1
    seq:
      - id: polygons
        type: polygon
        repeat: expr
        repeat-expr: num_pgons
  # https://github.com/volca02/openDarkEngine/blob/7a2d7baaf0fc5194a9066a635c6f44b0f7b26c56/src/base/loaders/BinFormat.h#L513
  polygon:
    seq:
      - id: index
        type: u2
      - id: data
        type: s2
      - id: type
        type: u1
        enum: polygon_type
      - id: num_verts
        type: u1
      - id: norm
        type: u2
      - id: d
        type: f4
      
  lights:
    params:
      - id: num_lights
        type: u1
    seq:
      - id: s
        type: light
        repeat: eos
  # https://github.com/volca02/openDarkEngine/blob/7a2d7baaf0fc5194a9066a635c6f44b0f7b26c56/src/base/loaders/BinFormat.h#L535
  light:
    seq:
      - id: material
        type: u2
      - id: point
        type: u2
      - id: packed_normal
        type: u4
  subobjects:
    params:
      - id: num_objects
        type: u1
    seq:
      - id: subobjects
        type: subobject
        repeat: expr
        repeat-expr: num_objects
  subobject:
    seq:
      - id: name
        type: str
        size: 8
        terminator: 0
        encoding: ASCII
      - id: movement
        type: u1
      - id: joint_number
        type: u4
      - id: min_range
        type: f4
      - id: max_range
        type: f4
      - id: transform_matrix
        type: f4
        repeat: expr
        repeat-expr: 9
      - id: axel_point
        type: vertex
      - id: child_sub_obj
        type: s2
      - id: next_sub_obj
        type: s2
      - id: vhot_start
        type: s2
      - id: sub_num_vhots
        type: s2
      - id: point_start
        type: s2
      - id: sub_num_points
        type: s2
      - id: light_start
        type: s2
      - id: sub_num_lights
        type: s2
      - id: norm_start
        type: s2
      - id: sub_num_norms
        type: s2
      - id: node_start
        type: s2
      - id: sub_num_nodes
        type: s2
      
  materials:
    params:
      - id: num_materials
        type: u1
    seq:
      - id: materials
        type: material
        repeat: expr
        repeat-expr: num_materials
  material:
    seq:
      - id: name
        type: str
        size: 16
        terminator: 0
        encoding: ASCII
      - id: type
        type: u1
        enum: material_type
      - id: slot_num
        type: u1
      - id: unused
        type: u8
  uvs:
    seq:
      - id: uvs
        type: uv
        repeat: eos
  vertices:
    params:
      - id: num_vertices
        type: u1
    seq:
      - id: vertices
        type: vertex
        repeat: expr
        repeat-expr: num_vertices
  normals:
    #params:
    #  - id: num_vertices
    #    type: u1
    seq:
      - id: normals
        type: vertex
        repeat: eos #expr
        #repeat-expr: num_vertices
  uv:
    seq:
      - id: x
        type: f4
      - id: y
        type: f4
  vertex:
    seq:
      - id: x
        type: f4
      - id: y
        type: f4
      - id: z
        type: f4
enums:
  material_type:
    0: tmap
    1: color
  polygon_type:
    0: none
    1: solid
    2: wide
    3: tmap
    0x1b: tmap_2
    0x39: solid_color_pal
    0x59: solid_color_vcolor