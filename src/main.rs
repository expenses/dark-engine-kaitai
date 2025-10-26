use std::collections::HashMap;

#[repr(C, packed)]
#[derive(Debug, serde::Serialize)]
struct LGWRCellHeader {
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
    sphere_center: [f32;3],
    sphere_radius: f32,
}

#[repr(C, packed)]
#[derive(Debug, serde::Serialize)]
struct Plane {
    normal: [f32; 3],
    distance: f32,
}

type LGVector = [f32;3];

#[derive(Debug, serde::Serialize)]
struct Cell {
    header: LGWRCellHeader,
    vertices: Vec<LGVector>,
    polys: Vec<LGWRPoly>,
    render_polys: Vec<LGWRRenderPoly>,
    indices: Vec<u8>,
    planes: Vec<Plane>,
    anim_lights: Vec<u16>,
    light_list: Vec<LGWRLightMapInfo>,
    lightmaps: Vec<Vec<u8>>,
    light_indices: Vec<u16>
}

#[repr(C, packed)]
#[derive(Debug, serde::Serialize)]
struct LGWRLightMapInfo {
    u_base: i16,
    v_base: i16,
    padded_width: i16,
    height: u8,
    width: u8,
    data_ptr: u32,           
    dynamic_light_ptr: u32, 
    anim_light_bitmask: u32,
}

fn read_cell(bytes: &mut &[u8]) -> Cell {
    let header: LGWRCellHeader = read(bytes);
    let vertices= (0..header.num_vertices)
        .map(|_| read(bytes))
        .collect();
    let polys = (0..header.num_polys).map(|_| read(bytes)).collect();
    let render_polys = (0..header.num_render_polys)
        .map(|_| read(bytes))
        .collect();
    let num_indices = read::<u32>(bytes);
    let indices = (0..num_indices).map(|_| read(bytes)).collect();
    let planes = (0..header.num_planes)
        .map(|_| read(bytes))
        .collect();
    let anim_lights = (0..header.num_anim_lights).map(|_| read(bytes)).collect();
    let light_list: Vec<LGWRLightMapInfo> = (0..header.num_render_polys).map(|_| {
        let lightmapinfo:LGWRLightMapInfo = read(bytes);
        assert_eq!({lightmapinfo.dynamic_light_ptr}, 0);
        assert_eq!({lightmapinfo.padded_width}, lightmapinfo.width as i16);
        if lightmapinfo.anim_light_bitmask != 0 {
            //dbg!(lightmapinfo.anim_light_bitmask);
        }
        lightmapinfo
    }).collect();
    
    Cell {
        vertices,
        polys,
        render_polys,
        indices,
        planes,
        anim_lights,
        lightmaps: light_list.iter().map(|list| {
            let count = 1 + list.anim_light_bitmask.count_ones();
            (0..count as u32*list.width as u32*list.height as u32).map(|_| read(bytes)).collect()
        }).collect(),
        light_list,
        header,
        light_indices: (0..read::<i32>(bytes)).map(|_| read(bytes)).collect(),
    }
}

#[repr(C, packed)]
#[derive(Debug, serde::Serialize)]
struct LGWRPoly {
    flags_: u8,
    num_vertices: u8,
    planeid: u8,
    clut_id: u8,
    destination: u16,
    motion_index: u8,
    padding: u8,
}

fn read<T>(bytes: &mut &[u8]) -> T {
    let mut v = unsafe { std::mem::MaybeUninit::uninit().assume_init() };
    unsafe {
            std::ptr::copy_nonoverlapping(bytes.as_ptr(), &mut v as *mut T as *mut u8, std::mem::size_of::<T>());
        }
        *bytes = &bytes[std::mem::size_of::<T>()..];
        v
}

#[repr(C, packed)]
#[derive(Debug, serde::Serialize)]
struct LGWRRenderPoly {
    tex_u: LGVector,
    tex_v: LGVector,
    u_base: u16,
    v_base: u16,
    texture_id: u8,
    texture_anchor: u8,
    cached_surface: u16,
    texture_mag: f32,
    center: LGVector,
}

#[repr(C, packed)]
#[derive(Debug)]
struct Version {
    major: u32,
    minor: u32,
}

fn read_version(bytes: &mut &[u8]) -> Version {
    read(bytes)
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

    let offset: u32 = read(&mut bytes);
    let version: Version = read(&mut bytes);

    dbg!(&offset, version);

    bytes = &bytes[256..];

    let deadbeef:u32 = read(&mut bytes);
    assert_eq!(deadbeef, 0xefbeadde_u32);

    let mut bytes = &filebytes[offset as usize..];

    let toc_count:u32 = read(&mut bytes);
    //dbg!(toc_count);

    let mut set = HashMap::new();

    for _ in 0..toc_count {
        let name = read_string(&mut bytes, 12);
        let offset: u32 = read(&mut bytes);
        let size: u32 = read(&mut bytes);

        let mut bytes = &filebytes[offset as usize..];
        let _chunk_name = read_string(&mut bytes, 12);

        let version = read_version(&mut bytes);
        let _pad: u32 = read(&mut bytes);

        let data = &bytes[..size as usize];

        set.insert(name, (data, version));
    }

    let (wr, version) = &set["WR"];
    let mut bytes = &wr[..];
    dbg!(version);
    let data_size: u32 = read(&mut bytes);
    let cell_count: u32 = read(&mut bytes);
    dbg!(cell_count);

    let cells: Vec<Cell> = (0..cell_count).map(|_| read_cell(&mut bytes)).collect();
    serde_json::to_writer(std::fs::File::create("dump.json").unwrap(), &cells);
}
