from thief_mis import ThiefMis
import sys
import numpy as np
from pxr import Usd, UsdGeom, UsdLux, Sdf, UsdShade

file = ThiefMis.from_file(sys.argv[1])

wr_section = None
txlist_section = None
position_properties = None

objects = {}

for i, entry in enumerate(file.entries):
    section = entry.section
    if hasattr(section, "content"):
        if type(section.content) is ThiefMis.WrSection:
            wr_section = section.content
        elif type(section.content) is ThiefMis.TxListSection:
            txlist_section = section.content
    if hasattr(section, "property_section"):
        for prop in section.property_section.properties:
            if not prop.id in objects:
                objects[prop.id] = {}
            objects[prop.id][section.name[2::]] = prop.value
        if (
            len(section.property_section.properties) > 0
            and type(section.property_section.properties[0].value) is bytes
        ):
            print(i, section.name)

stage = Usd.Stage.CreateNew("stage.usdc")
UsdGeom.SetStageUpAxis(stage, UsdGeom.Tokens.z)


def vec_to_list(vec):
    return np.array((vec.x, vec.y, vec.z))


for id, object in objects.items():
    if not "Position" in object:
        continue
    position = object["Position"].position
    for key in list(object.keys()):
        if (
            key.startswith("Phys")
            or key.startswith("AI")
            or key == "Position"
            or key == "Collision"
            or key == "StTweqJoi"
        ):
            del object[key]
    name = "object"
    if "SymName" in object:
        name = object["SymName"].str
    if "Light" in object:
        if "Spotlight" in object:
            s = object["Spotlight"]
            print(s.inner, s.outer, s.distance)
            del object["Spotlight"]
        print(object)
        l = object["Light"]
        # print(l.brightness, vec_to_list(l.offset), l.radius)
        prim = UsdLux.SphereLight.Define(stage, f"/lights/light_{id}")
        prim.CreateIntensityAttr().Set(l.brightness / 100)
    else:
        prim = UsdGeom.Xform.Define(stage, f"/objects/object_{id}")
    prim.AddTranslateOp().Set(tuple(vec_to_list(position)))
    if "Collision" in object:
        del object["Collision"]
    if "Scripts" in object:
        del object["Scripts"]
    if "DonorType" in object:
        del object["DonorType"]
    if "RenderTyp" in object:
        del object["RenderTyp"]

    if object != {}:
        pass  # print(object)
    """
    elif x.id in light_colors:
        li = UsdLux.SphereLight.Define(stage, f"/colored_lights/{name}_{x.id}")
        li.CreateIntensityAttr().Set(50/100)
        li.AddTranslateOp().Set(vec_to_list(x.value.position))
        #print(light_colors[x.id].hue, light_colors[x.id].saturation)
    elif x.id in spotlights:
        li = UsdLux.SphereLight.Define(stage, f"/spotlights/{name}_{x.id}")
        li.CreateIntensityAttr().Set(50/100)
        li.AddTranslateOp().Set(vec_to_list(x.value.position))
    else:
        xform =UsdGeom.Xform.Define(stage, f"/objects/{name}_{x.id}")
        xform.AddTranslateOp().Set(vec_to_list(x.value.position))
    """


def add_material(mesh, path, filename):
    mat = UsdShade.Material.Define(stage, path)
    shader = UsdShade.Shader.Define(stage, f"{path}/Shader")
    shader.CreateIdAttr("UsdPreviewSurface")

    st = UsdShade.Shader.Define(stage, f"{path}/STReader")
    st.CreateIdAttr("UsdPrimvarReader_float2")
    st.CreateInput("varname", Sdf.ValueTypeNames.Token).Set("st")

    tex = UsdShade.Shader.Define(stage, f"{path}/Texture")
    tex.CreateIdAttr("UsdUVTexture")
    tex.CreateInput("file", Sdf.ValueTypeNames.Asset).Set(filename)
    tex.CreateInput("st", Sdf.ValueTypeNames.TexCoord2f).ConnectToSource(
        st.CreateOutput("result", Sdf.ValueTypeNames.TexCoord2f)
    )
    tex.CreateInput("wrapS", Sdf.ValueTypeNames.Token).Set("repeat")
    tex.CreateInput("wrapT", Sdf.ValueTypeNames.Token).Set("repeat")

    shader.CreateInput("diffuseColor", Sdf.ValueTypeNames.Color3f).ConnectToSource(
        tex.CreateOutput("rgb", Sdf.ValueTypeNames.Color3f)
    )
    mat.CreateSurfaceOutput().ConnectToSource(
        shader.CreateOutput("surface", Sdf.ValueTypeNames.Color3f)
    )
    UsdShade.MaterialBindingAPI(mesh).Bind(mat)


def handle(anchor, render_poly, point):
    texture_size = 128
    u_scale = 64/texture_size
    v_scale = 64/texture_size
    u = vec_to_list(render_poly.tex_u)
    v = vec_to_list(render_poly.tex_v)
    u2 = np.dot(u,u)
    v2 = np.dot(v,v)
    
    u = u * u_scale / u2
    v = v * v_scale / v2
    
    u_base = render_poly.u_base / (16.0*256.0) * u_scale
    v_base = render_poly.v_base / (16.0*256.0) * v_scale
    
    delta = vec_to_list(point) - vec_to_list(anchor)
    
    return [
        (np.dot(delta, u) + u_base),
        (np.dot(delta, v) + v_base),
    ]


indices = []
num_vertices = []
vertices = []
uvs = []
last_texture_id = None
num_meshes = 0


def compute_uv(base, U, V, p, u_base, v_base):
    d = p - base

    # Compute dot products
    UU = np.dot(U, U)
    VV = np.dot(V, V)
    UV = np.dot(U, V)
    dU = np.dot(d, U)
    dV = np.dot(d, V)

    # Determinant
    det = UU * VV - UV * UV

    # Solve for Δu and Δv
    du = (dU * VV - dV * UV) / det
    dv = (dV * UU - dU * UV) / det

    # Compute u, v
    u = u_base + du
    v = v_base + dv
    return u, v

for i, cell in enumerate(wr_section.cells):
    offset = 0
    for j, (poly, render_poly) in enumerate(zip(cell.polys, cell.render_polys)):
        index = offset
        offset += poly.num_vertices

        if render_poly.texture_id >= 247:
            continue

        if render_poly.texture_id != last_texture_id:
            if len(vertices) > 0:
                tex = txlist_section.textures[last_texture_id]
                family = txlist_section.families[tex.family_id - 1]
                # print(tex,family)
                prim = UsdGeom.Mesh.Define(stage, f"/cells/mesh_{num_meshes}")
                add_material(
                    prim, f"/cells/mesh_{num_meshes}/mat", f"fam/{tex.name}.png"
                )
                prim.CreateFaceVertexIndicesAttr().Set(indices)
                prim.CreateFaceVertexCountsAttr().Set(num_vertices)
                prim.CreatePointsAttr().Set(vertices)
                UsdGeom.PrimvarsAPI(prim).CreatePrimvar(
                    "primvars:st", Sdf.ValueTypeNames.TexCoord2fArray, "faceVarying"
                ).Set(uvs)
                num_meshes += 1
                indices = []
                num_vertices = []
                vertices = []
                uvs = []
            last_texture_id = render_poly.texture_id
        texture = txlist_section.textures[render_poly.texture_id]
        texture_family = txlist_section.families[texture.family_id - 1]
        anchor = cell.vertices[render_poly.texture_anchor]
        for sub_offset in range(poly.num_vertices - 2):
            a = cell.vertices[cell.indices[index]]
            b = cell.vertices[cell.indices[index + sub_offset + 1]]
            c = cell.vertices[cell.indices[index + sub_offset + 2]]
            uvs.append(handle(anchor, render_poly, a))
            uvs.append(handle(anchor, render_poly, b))
            uvs.append(handle(anchor, render_poly, c))
            indices.append(len(vertices))
            vertices.append(vec_to_list(a))
            indices.append(len(vertices))
            vertices.append(vec_to_list(b))
            indices.append(len(vertices))
            vertices.append(vec_to_list(c))
            num_vertices.append(3)
        # print(max_index, len(cell.vertices))

print(wr_section._parent.version.major, wr_section._parent.version.minor)
stage.Save()
