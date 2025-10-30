from thief_mis import ThiefMis
from pcx import Pcx
import sys
import numpy as np
import os
import colorsys
from pxr import Usd, UsdGeom, UsdLux, Sdf, UsdShade, Gf

file = ThiefMis.from_file(sys.argv[1])

wr_section = None
txlist_section = None
position_properties = None

objects = {}

for i, entry in enumerate(file.entries):
    if (
        not entry.name.startswith("AI_")
        and not entry.name.startswith("L$")
        and not entry.name.startswith("LD$")
    ):
        print(i, entry.name)
    if type(entry.content) is ThiefMis.WrSection:
        wr_section = entry.content
    elif type(entry.content) is ThiefMis.TxListSection:
        txlist_section = entry.content
    for prop in entry.properties or []:
        if not prop.id in objects:
            objects[prop.id] = {}
        objects[prop.id][entry.property_name] = prop.value

stage = Usd.Stage.CreateNew("stage.usdc")
UsdGeom.SetStageUpAxis(stage, UsdGeom.Tokens.z)
UsdGeom.SetStageMetersPerUnit(stage, 1.0)


def vec_to_list(vec):
    return np.array((vec.x, vec.y, vec.z))


def ang_to_np(angle):
    # https://github.com/dima424658/darkengine/blob/4aa92d74e727a503954eb01914f69b3997324fc3/libsrc/matrix/mxang.h#L17
    ang_pi = 0x8000
    return vec_to_list(position.facing) * 180 / ang_pi


def sanitize(name):
    return (
        name.replace(" ", "_")
        .replace("-", "_")
        .replace("#", "_")
        .replace(".", "_")
        .replace("(", "_")
        .replace(")", "_")
        .replace(":", "_")
    )


for id, object in objects.items():
    if not "Position" in object:
        continue
    position = object["Position"]

    name = "object"
    if "Light" in object:
        name = "light"
    if "SymName" in object:
        name += "_" + sanitize(object["SymName"].str)
    if "QBName" in object:
        name += "_" + sanitize(object["QBName"].str)
    for key in [
        "Position",
        "QBVal",
        "Logs1",
        "Scripts",
        "EcoType",
        "DelayTime",
        "Immobile",
        "Z-Bias",
        "HasRefs",
        "CretPose",
        "QBName",
        "Collision",
        "PhysType",
        "PhysState",
        "Scale",
        "Ecology",
        "PhysDims",
        "PhysContr",
        "PhysAttr",
        "RenderTyp",
    ]:
        if key in object:
            del object[key]
    if object != {}:
        pass  # print(name, object)
    if "Light" in object:
        l = object["Light"]
        prim = UsdLux.SphereLight.Define(stage, f"/lights/{name}_{id}")
        prim.CreateIntensityAttr(l.brightness)
        if "Spotlight" in object:
            s = object["Spotlight"]
            if (s.inner, s.outer) != (0,0):
                shaping = UsdLux.ShapingAPI.Apply(prim.GetPrim())
                shaping.CreateShapingConeAngleAttr(s.outer)
                shaping.CreateShapingConeSoftnessAttr((s.outer - s.inner) / s.outer)
        if "LightColo" in object:
            c = object["LightColo"]
            prim.CreateColorAttr(colorsys.hsv_to_rgb(c.hue, c.saturation, 1))
    else:
        prim = UsdGeom.Xform.Define(stage, f"/objects/{name}_{id}")
    prim.AddTranslateOp().Set(tuple(vec_to_list(position.position)))
    prim.AddRotateXYZOp().Set(tuple(ang_to_np(position.facing)))

images = {}
fam_dirs = os.listdir("fam")
fam_dirs = dict((file.lower(), file) for file in fam_dirs)

for i, texture in enumerate(txlist_section.textures):
    if texture.family == None:
        continue
    family = fam_dirs[texture.family.lower()]

    files = os.listdir(f"fam/{family}")
    files = dict((file.lower(), file) for file in files)
    path = f"fam/{family}/{files[f'{texture.name.lower()}.pcx']}"
    pcx = Pcx.from_file(path)

    images[i] = (
        f"{os.path.splitext(path)[0]}.png",
        (pcx.hdr.img_x_max + 1, pcx.hdr.img_y_max + 1),
    )

materials = {}

print("Creating materials")

for i, (filepath, size) in images.items():
    path = f"/materials/material_{i}"
    materials[i] = UsdShade.Material.Define(stage, path)
    shader = UsdShade.Shader.Define(stage, f"{path}/Shader")
    shader.CreateIdAttr("UsdPreviewSurface")

    st = UsdShade.Shader.Define(stage, f"{path}/STReader")
    st.CreateIdAttr("UsdPrimvarReader_float2")
    st.CreateInput("varname", Sdf.ValueTypeNames.Token).Set("st")

    tex = UsdShade.Shader.Define(stage, f"{path}/Texture")
    tex.CreateIdAttr("UsdUVTexture")
    tex.CreateInput("file", Sdf.ValueTypeNames.Asset).Set(filepath)
    tex.CreateInput("st", Sdf.ValueTypeNames.TexCoord2f).ConnectToSource(
        st.CreateOutput("result", Sdf.ValueTypeNames.TexCoord2f)
    )
    tex.CreateInput("wrapS", Sdf.ValueTypeNames.Token).Set("repeat")
    tex.CreateInput("wrapT", Sdf.ValueTypeNames.Token).Set("repeat")

    shader.CreateInput("diffuseColor", Sdf.ValueTypeNames.Color3f).ConnectToSource(
        tex.CreateOutput("rgb", Sdf.ValueTypeNames.Color3f)
    )
    shader.CreateInput("specularColor", Sdf.ValueTypeNames.Color3f).Set(
        Gf.Vec3f(0.0, 0.0, 0.0)
    )
    shader.CreateInput("roughness", Sdf.ValueTypeNames.Float).Set(1.0)
    shader.CreateInput("useSpecularWorkflow", Sdf.ValueTypeNames.Int).Set(1)

    materials[i].CreateSurfaceOutput().ConnectToSource(
        shader.CreateOutput("surface", Sdf.ValueTypeNames.Color3f)
    )


def handle(render_poly, point, image_size):
    u_scale = 64 / image_size[0]
    v_scale = 64 / image_size[1]
    u = vec_to_list(render_poly.tex_u)
    v = vec_to_list(render_poly.tex_v)
    u2 = np.dot(u, u)
    v2 = np.dot(v, v)

    u = u * u_scale / u2
    v = v * v_scale / v2

    u_base = render_poly.u_base / (16.0 * 256.0) * u_scale
    v_base = render_poly.v_base / (16.0 * 256.0) * v_scale

    delta = vec_to_list(point) - vec_to_list(render_poly.anchor_vertex)

    return [
        (np.dot(delta, u) + render_poly.u_base / 4096),
        1.0 - (np.dot(delta, v) + render_poly.v_base / 4096),
    ]


indices = []
num_vertices = []
vertices = []
uvs = []
last_texture_id = None
num_meshes = 0

print("Creating meshes")

for i, cell in enumerate(wr_section.cells):
    for j, render_poly in enumerate(cell.render_polys):
        if render_poly.texture_id >= 247:
            continue

        if render_poly.texture_id != last_texture_id:
            if len(vertices) > 0:
                prim = UsdGeom.Mesh.Define(stage, f"/cells/mesh_{num_meshes}")
                UsdShade.MaterialBindingAPI(prim).Bind(materials[last_texture_id])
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
        if last_texture_id == 0:
            continue
        image_size = images[last_texture_id][1]
        for p in (
            cell.vertices[i]
            for i in cell.indices[render_poly.poly.offset : render_poly.poly.end_offset]
        ):
            uvs.append(handle(render_poly, p, image_size))
            indices.append(len(vertices))
            vertices.append(vec_to_list(p))
        num_vertices.append(render_poly.poly.num_vertices)

stage.Save()
