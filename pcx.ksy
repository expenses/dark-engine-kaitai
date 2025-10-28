meta:
  id: pcx
  file-extension: pcx
  endian: le

seq:
  - id: magic
    contents: [0x0a]
  - id: version
    type: u1
  - id: encoding
    type: u1
  - id: image_plane_bits
    type: u1
  - id: min_x_position
    type: u2
  - id: min_y_position
    type: u2
  - id: max_x_position
    type: u2
  - id: max_y_position
    type: u2
  - id: horizontal_dpi
    type: u2
  - id: vertical_dpi
    type: u2
  - id: palette
    size: 48
  - id: reserved
    type: u1
  - id: num_color_planes
    type: u1
  - id: num_color_planes_scan_line_bytes
    type: u2
  - id: palette_mode
    type: u2
  - id: horizontal_source_res
    type: u2
  - id: vertical_source_res
    type: u2
  - id: reserved_2
    size: 54