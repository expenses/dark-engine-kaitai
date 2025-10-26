use std::collections::HashMap;

fn read_u32(bytes: &mut &[u8]) -> u32 {
    let int = <[u8; 4]>::try_from(&bytes[..4]).unwrap();
    *bytes = &bytes[4..];
    u32::from_le_bytes(int)
}

fn read_u16(bytes: &mut &[u8]) -> u16 {
    let int = <[u8; 2]>::try_from(&bytes[..2]).unwrap();
    *bytes = &bytes[2..];
    u16::from_le_bytes(int)
}

fn read_i32(bytes: &mut &[u8]) -> i32 {
    let int = <[u8; 4]>::try_from(&bytes[..4]).unwrap();
    *bytes = &bytes[4..];
    i32::from_le_bytes(int)
}

fn read_f32(bytes: &mut &[u8]) -> f32 {
    let int = <[u8; 4]>::try_from(&bytes[..4]).unwrap();
    *bytes = &bytes[4..];
    f32::from_le_bytes(int)
}

fn read_u8(bytes: &mut &[u8]) -> u8 {
    let byte = bytes[0];
    *bytes = &bytes[1..];
    byte
}

#[derive(Debug)]
struct CellHeader {
    num_vertices: u8,
    num_polys: u8,
    num_render_polys: u8,
    num_portal_polys: u8,
    num_planes: u8,
    medium: u8,
    flags_: u8,
    portal_vertex_list: i32,
    num_vlist: u16,
    num_anim_lights: u8,
    motion_index: u8,
    sphere_center: [f32; 3],
    sphere_radius: f32,
}

fn read_cell_header(bytes: &mut &[u8]) -> CellHeader {
    CellHeader {
        num_vertices: read_u8(bytes),
        num_polys: read_u8(bytes),
        num_render_polys: read_u8(bytes),
        num_portal_polys: read_u8(bytes),
        num_planes: read_u8(bytes),
        medium: read_u8(bytes),
        flags_: read_u8(bytes),
        portal_vertex_list: read_i32(bytes),
        num_vlist: read_u16(bytes),
        num_anim_lights: read_u8(bytes),
        motion_index: read_u8(bytes),
        sphere_center: [read_f32(bytes), read_f32(bytes), read_f32(bytes)],
        sphere_radius: read_f32(bytes),
    }
}

#[derive(Debug)]
struct Plane {
    normal: [f32; 3],
    distance: f32,
}

#[derive(Debug)]
struct Cell<'a> {
    header: CellHeader,
    vertices: Vec<[f32; 3]>,
    polys: Vec<Poly>,
    render_polys: Vec<RenderPoly>,
    indices: &'a [u8],
    planes: Vec<Plane>,
}

fn read_cell<'a>(bytes: &mut &'a [u8]) -> Cell<'a> {
    let header = read_cell_header(bytes);
    Cell {
        vertices: (0..header.num_vertices)
            .map(|_| [read_f32(bytes), read_f32(bytes), read_f32(bytes)])
            .collect(),
        polys: (0..header.num_polys).map(|_| read_poly(bytes)).collect(),
        render_polys: (0..header.num_render_polys)
            .map(|_| read_render_poly(bytes))
            .collect(),
        indices: {
            let index_count = read_u32(bytes);
            dbg!(index_count);
            let indices = &bytes[..index_count as usize];
            //dbg!(indices);
            indices //read_u32(bytes) as usize
        },
        planes: (0..header.num_planes)
            .map(|_| Plane {
                normal: [read_f32(bytes), read_f32(bytes), read_f32(bytes)],
                distance: read_f32(bytes),
            })
            .collect(),
        header,
    }
}

#[derive(Debug)]
struct Poly {
    flags_: u8,
    num_vertices: u8,
    planeid: u8,
    clut_id: u8,
    destination: u16,
    motion_index: u8,
    padding: u8,
}

fn read_poly(bytes: &mut &[u8]) -> Poly {
    Poly {
        flags_: read_u8(bytes),
        num_vertices: read_u8(bytes),
        planeid: read_u8(bytes),
        clut_id: read_u8(bytes),
        destination: read_u16(bytes),
        motion_index: read_u8(bytes),
        padding: read_u8(bytes),
    }
}

#[derive(Debug)]
struct RenderPoly {
    tex_u: [f32; 3],
    tex_v: [f32; 3],
    u_base: u16,
    v_base: u16,
    texture_id: u8,
    texture_anchor: u8,
    cached_surface: u16,
    texture_mag: f32,
    center: [f32; 3],
}

fn read_render_poly(bytes: &mut &[u8]) -> RenderPoly {
    RenderPoly {
        tex_u: [read_f32(bytes), read_f32(bytes), read_f32(bytes)],
        tex_v: [read_f32(bytes), read_f32(bytes), read_f32(bytes)],
        u_base: read_u16(bytes),
        v_base: read_u16(bytes),
        texture_id: read_u8(bytes),
        texture_anchor: read_u8(bytes),
        cached_surface: read_u16(bytes),
        texture_mag: read_f32(bytes),
        center: [read_f32(bytes), read_f32(bytes), read_f32(bytes)],
    }
}

#[derive(Debug)]
struct Version {
    major: u32,
    minor: u32,
}

fn read_version(bytes: &mut &[u8]) -> Version {
    Version {
        major: read_u32(bytes),
        minor: read_u32(bytes),
    }
}

fn read_string<'a>(bytes: &mut &'a [u8], length: usize) -> &'a str {
    let name = std::ffi::CStr::from_bytes_until_nul(&bytes[..length])
        .unwrap()
        .to_str()
        .unwrap();

    *bytes = &bytes[length..];

    name
}

fn main() {
    let filename = std::env::args().nth(1).unwrap();
    let filebytes = std::fs::read(filename).unwrap();
    let mut bytes = &filebytes[..];

    let offset = read_u32(&mut bytes);
    let version = read_version(&mut bytes);

    //dbg!(&offset, version);

    bytes = &bytes[256..];

    let deadbeef = read_u32(&mut bytes);
    assert_eq!(deadbeef, 0xefbeadde_u32);

    let mut bytes = &filebytes[offset as usize..];

    let toc_count = read_u32(&mut bytes);
    //dbg!(toc_count);

    let mut set = HashMap::new();

    for _ in 0..toc_count {
        let name = read_string(&mut bytes, 12);
        let offset = read_u32(&mut bytes);
        let size = read_u32(&mut bytes);

        let mut bytes = &filebytes[offset as usize..];
        let _chunk_name = read_string(&mut bytes, 12);

        let _version = read_version(&mut bytes);
        let _pad = read_u32(&mut bytes);

        let data = &bytes[..size as usize];

        set.insert(name, data);
    }

    let wr = set["WR"];
    let mut bytes = &wr[..];
    let data_size = read_u32(&mut bytes);
    let cell_count = read_u32(&mut bytes);
    dbg!(cell_count);

    for cell in 0..cell_count {
        dbg!(&read_cell(&mut bytes));
    }

    //dbg!(data_size, cell_count);
}
