meta:
  id: thief_mis
  endian: le
  file-extension: mis
  title: Thief Mission Binary
  ks-version: 0.9

seq:
  - id: offset
    type: u4
  - id: version
    type: version
instances:
  toc:
    pos: offset
    type: toc
  entries:
    value: toc.entries

types:
  toc:
    seq:
      - id: num_entries
        type: u4
      - id: entries
        type: entry
        repeat: expr
        repeat-expr: num_entries

  entry:
    seq:
      - id: name
        type: strz
        encoding: ASCII
        size: 12
      - id: offset
        type: u4
      - id: size
        type: u4
    instances:
      section:
        io: _root._io
        pos: offset
        type: section(size)
      version:
        value: section.version
      properties:
        value: section.property_content.properties
        if: section.is_property
      content:
        value: section.content
        if: section.is_property == false
      property_name:
        value: section.property_name
  str16:
    seq:
      - id: str
        type: strz
        encoding: ASCII
        size: 16
  version:
    seq:
      - id: major
        type: u4
      - id: minor
        type: u4
  section:
    params:
      - id: content_size
        type: u4
    seq:
      - id: name
        type: strz
        encoding: ASCII
        size: 12
      - id: version
        type: version
      - id: pad
        type: u4
      - id: content
        if: is_property == false
        type:
          switch-on: name
          cases:
            '"WR"': wr_section(false)
            '"WRRGB"': wr_section(true)
            '"TXLIST"': tx_list_section
            '"ROOM_EAX"': room_eax_section
            '"FAMILY"': family_section
            '"OBJ_MAP"': object_map_section
            #'"MultiBrush"': multibrush_section
        size: content_size
      - id: property_content
        type: property_section(property_name)
        if: is_property
        size: content_size
    instances:
      is_property:
          value: name.substring(0,2) == 'P$'
      property_name:
        value: name.substring(2,12)
        if: is_property
  ai_section:
    seq:
      - id: num_fields
        type: u4
      - id: fields
        type: ai_field
        repeat: expr
        repeat-expr: num_fields
      - id: unknown
        type: u4
  ai_field:
    seq:
      - id: str
        type: varstr
      - id: unknown
        size: 20
  family_section:
    seq:
      - id: string_size
        type: u4
      - id: num_strings
        type: u4
      - id: strings
        type: strz
        size: string_size
        encoding: ASCII
        repeat: expr
        repeat-expr: num_strings
  room_eax_section:
    seq:
      - id: num_items
        type: u4
      - id: items
        type: u4
        repeat: expr
        repeat-expr: num_items
  multibrush_section:
    seq:
      - id: len
        type: u4
      - id: a
        type: varstr
      - id: b
        type: u4
      - id: c
        type: varstr
  object_map_section:
    seq:
      - id: objects
        type: obj
        repeat: eos
  obj:
    seq:
      - id: id
        type: s4
      - id: name
        type: varstr
  property_section:
    params:
      - id: name
        type: str
    seq:
      - id: properties
        type: property(name)
        repeat: eos
  property:
    params:
      - id: name
        type: str
    seq:
      - id: id
        type: u4
      - id: size
        type: u4
      - id: value
        type:
          switch-on: name
          cases:
            '"AmbientHa"': ambient_ha_property
            '"Spotlight"': spotlight_property
            '"Book"': varstr
            '"ParticleG"': particle_group_property
            '"WaterColo"': water_color_property
            '"SpchVoice"': speech_voice_property
            '"SymName"': varstr
            '"MAX_HP"': u4
            '"HitPoints"': u4
            '"Position"': position_property
            '"ModelName"': str16
            '"BookArt"': varstr
            '"Scale"': vec3
            '"Material "': material_property
            '"Class Tag"': material_property
            '"RenderTyp"': u4
            '"PhysDims"': phys_dims_property
            '"ExtraLigh"': extra_light_property
            '"Light"': light_property
            '"LightColo"': light_col_property
            '"Creature"': creature_property
            '"Scripts"': scripts_property
            '"Locked"': b32
            '"DonorType"': s4
            '"StackCoun"': s4
            '"HasRefs"': b32
            '"AnimLight"': anim_light_property
            '"QBName"': varstr
            '"UseMsg"': varstr
            '"RepConten"': rep_content_property
            '"RepHacked"': rep_content_property
            '"HackText"': varstr
        size: size
  varstr:
    seq:
      - id: size
        type: u4
      - id: str
        type: strz
        size: size
        encoding: ASCII
  rep_content_property:
    seq:
      - id: name
        type: strz
        size: 64
        encoding: ASCII
        repeat: expr
        repeat-expr: 6
  anim_light_property:
    seq:
      - id: unknown1
        type: s4
      - id: offset
        type: vec3
      - id: unknown2
        size: 4
      - id: cellindex
        type: s2
      - id: hitcells
        type: s2
      - id: lightnum
        type: s2
      - id: mode
        type: s2
      - id: brightentime
        type: s4
      - id: dimtime
        type: s4
      - id: minbrightness
        type: f4
      - id: maxbrightness
        type: f4
      - id: unknown3
        type: s4
      - id: rising
        type: b32
      - id: countdown
        type: s4
      - id: inactive
        type: b32
      - id: radius
        type: f4
      - id: unknown4
        type: s4
  scripts_property:
    seq:
      - id: scripts
        type: strz
        size: 32
        encoding: ASCII
        repeat: expr
        repeat-expr: 4
      - id: dontinherit
        type: b32
  creature_property:
    seq:
      - id: type
        type: u4
        enum: creaturetype
  light_property:
    seq:
      - id: brightness
        type: f4
      - id: offset
        type: vec3
      - id: radius
        type: f4
  light_col_property:
    seq:
      - id: hue
        type: f4
      - id: saturation
        type: f4
  phys_dims_property:
    seq:
      - id: radius
        type: f4
        repeat: expr
        repeat-expr: 2
      - id: offset
        type: vec3
        repeat: expr
        repeat-expr: 2
      - id: size
        type: vec3
      - id: pointterrain
        type: b32
  extra_light_property:
    seq:
      - id: factor
        type: f4
      - id: isadditive
        type: b32
  material_property:
    seq:
      - id: value
        type: u4
      - id: tags
        type: strz
        size: 252
        encoding: ASCII
  position_property:
    seq:
      - id: position
        type: vec3
      - id: cell
        contents: [0xff, 0xff]
      - id: zero
        contents: [0xff, 0xff]
      - id: facing
        type: s2vec3
  water_color_property:
    seq:
      - id: red
        type: u1
      - id: green
        type: u1
      - id: blue
        type: u1
      - id: zero
        contents: [0x00]
      - id: alpha
        type: f4
  speech_voice_property:
    seq:
      - id: label
        type: strz
        size: 16
        encoding: ASCII
  particle_group_property:
    seq:
      - id: unknown1
        type: s4
        repeat: expr
        repeat-expr: 10
      - id: type
        type: u4
      - id: motion
        type: u4
      - id: animation
        type: u4
      - id: unknown2
        type: s4
        repeat: expr
        repeat-expr: 2
      - id: num_particles
        type: u4
      - id: unknown3
        type: s4
        repeat: expr
        repeat-expr: 6
      - id: velocity
        type: vec3
      - id: gravity
        type: vec3
      - id: colors
        type: u1
        repeat: expr
        repeat-expr: 3
      - id: alpha
        type: u1
      
  ambient_ha_property:
    seq:
      - id: radius
        type: s4
      - id: volume
        type: s4
      - id: flags
        type: u4
      - id: schema
        type: strz
        encoding: ASCII
        size: 16
      - id: aux
        type: strz
        encoding: ASCII
        size: 16
        repeat: expr
        repeat-expr: 2
  spotlight_property:
    seq:
      - id: inner
        type: f4
      - id: outer
        type: f4
      - id: distance
        type: f4
  tx_list_section:
    seq:
      - id: length
        type: u4
      - id: num_textures
        type: u4
      - id: num_families
        type: u4
      - id: families
        type: strz
        size: 16
        encoding: ASCII
        repeat: expr
        repeat-expr: num_families
      - id: textures
        type: tex
        repeat: expr
        repeat-expr: num_textures
  tex:
    seq:
      - id: flags
        type: u1
      - id: family_id
        type: u1
      - id: pad
        type: u2
      - id: name
        type: strz
        size: 16
        encoding: ASCII
    instances:
      family:
        value: _parent.families[family_id - 1]
        if: family_id > 0
  wr_section:
    params:
      - id: is_rgb
        type: bool
    seq:
      - id: len_cells
        type: u4
      - id: num_cells
        type: u4
      - id: cells
        type: cell(is_rgb)
        repeat: expr
        repeat-expr: num_cells
  cell:
    params:
      - id: is_rgb
        type: bool
    seq:
      - id: header
        type: cell_header
      - id: vertices
        type: vec3
        repeat: expr
        repeat-expr: header.num_vertices
      - id: polys
        type: |
          poly(polys.size != 0 ? polys.last.end_offset : 0)
        repeat: expr
        repeat-expr: header.num_polys
      - id: render_polys
        type: render_poly(_index)
        repeat: expr
        repeat-expr: header.num_render_polys
      - id: num_indices
        type: u4
      - id: indices
        type: u1
        repeat: expr
        repeat-expr: num_indices
      - id: planes
        type: plane
        repeat: expr
        repeat-expr: header.num_planes
      - id: anim_lights
        type: u2
        repeat: expr
        repeat-expr: header.num_anim_lights
      - id: light_list
        type: lightmap_info
        repeat: expr
        repeat-expr: header.num_render_polys
      - id: lightmaps
        type: lightmap(light_list[_index], is_rgb)
        repeat: expr
        repeat-expr: header.num_render_polys
      - id: num_light_indices
        type: u4
      - id: light_indices
        type: u2
        repeat: expr
        repeat-expr: num_light_indices
  lightmap:
    params:
      - id: light
        type: lightmap_info
      - id: is_rgb
        type: bool
    seq:
      - id: num_lights
        type: popcount(light.anim_light_bitmask)
      - id: data
        type:
          switch-on: is_rgb
          cases:
            true: u2
            false: u1
        repeat: expr
        repeat-expr: light.width * light.height * (1 + num_lights.c)

  lightmap_info:
    seq:
      - id: u_base
        type: s2
      - id: v_base
        type: s2
      - id: padded_width
        type: s2
      - id: height
        type: u1
      - id: width
        type: u1
      - id: data_ptr
        type: u4
      - id: dynamic_light_ptr
        type: u4
      - id: anim_light_bitmask
        type: u4
  plane:
    seq:
      - id: normal
        type: vec3
      - id: distance
        type: f4
  poly:
    params:
      - id: offset
        type: u4
    seq:
      - id: flags
        type: u1
      - id: num_vertices
        type: u1
      - id: planeid
        type: u1
      - id: clut_id
        type: u1
      - id: destination
        type: u2
      - id: motion_index
        type: u1
      - id: padding
        type: u1
    instances:
      end_offset:
        value: offset + num_vertices
  render_poly:
    params:
      - id: poly_index
        type: u4
    seq:
      - id: tex_u
        type: vec3
      - id: tex_v
        type: vec3
      - id: u_base
        type: u2
      - id: v_base
        type: u2
      - id: texture_id
        type: u1
      - id: texture_anchor
        type: u1
      - id: cached_surface
        type: u2
      - id: texture_mag
        type: f4
      - id: center
        type: vec3
    instances:
      poly:
        value: _parent.polys[poly_index]
      anchor_vertex:
        value: _parent.vertices[texture_anchor]
  cell_header:
    seq:
      - id: num_vertices
        type: u1
      - id: num_polys
        type: u1
      - id: num_render_polys
        type: u1
      - id: num_portal_polys
        type: u1
      - id: num_planes
        type: u1
      - id: medium
        type: u1
      - id: flags
        type: u1
      - id: portal_vertex_list
        type: s4
      - id: num_vlist
        type: u2
      - id: num_anim_lights
        type: u1
      - id: motion_index
        type: u1
      - id: sphere_center
        type: vec3
      - id: sphere_radius
        type: f4
  vec3:
    seq:
      - id: x
        type: f4
      - id: y
        type: f4
      - id: z
        type: f4
  s2vec3:
    seq:
      - id: x
        type: s2
      - id: y
        type: s2
      - id: z
        type: s2
  popcount:
    doc-ref: 'https://graphics.stanford.edu/~seander/bithacks.html#CountBitsSetNaive'
    -webide-representation: 'popcount({v}) = {c:dec}'
    params:
      - id: v
        type: u4
    seq:
      - id: steps
        type: |
          popcount_step(
            steps.size != 0 ? steps.last.interm_c : 0,
            steps.size != 0 ? steps.last.interm_v : v,
          )
        repeat: until
        repeat-until: _.interm_v == 0
    instances:
      c:
        value: steps.last.interm_c
  popcount_step:
    -webide-representation: 'c = {interm_c:dec}, v = {interm_v}'
    params:
      - id: prev_c
        type: u1
      - id: prev_v
        type: u4
    instances:
      interm_c:
        value: prev_c + (prev_v & 1)
      interm_v:
        value: prev_v >> 1

enums:
  creaturetype:
    0: humanoid
    10: rope
    11: zombie
    12: small_spider