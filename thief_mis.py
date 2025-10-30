# This is a generated file! Please edit source .ksy file and use kaitai-struct-compiler to rebuild
# type: ignore

import kaitaistruct
from kaitaistruct import KaitaiStruct, KaitaiStream, BytesIO
from enum import IntEnum


if getattr(kaitaistruct, 'API_VERSION', (0, 9)) < (0, 11):
    raise Exception("Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s" % (kaitaistruct.__version__))

class ThiefMis(KaitaiStruct):

    class Creaturetype(IntEnum):
        humanoid = 0
        rope = 10
        zombie = 11
        small_spider = 12
    def __init__(self, _io, _parent=None, _root=None):
        super(ThiefMis, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self
        self._read()

    def _read(self):
        self.offset = self._io.read_u4le()
        self.version = ThiefMis.Version(self._io, self, self._root)


    def _fetch_instances(self):
        pass
        self.version._fetch_instances()
        _ = self.toc
        if hasattr(self, '_m_toc'):
            pass
            self._m_toc._fetch_instances()


    class AiField(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(ThiefMis.AiField, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.str = ThiefMis.Varstr(self._io, self, self._root)
            self.unknown = self._io.read_bytes(20)


        def _fetch_instances(self):
            pass
            self.str._fetch_instances()


    class AiSection(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(ThiefMis.AiSection, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.num_fields = self._io.read_u4le()
            self.fields = []
            for i in range(self.num_fields):
                self.fields.append(ThiefMis.AiField(self._io, self, self._root))

            self.unknown = self._io.read_u4le()


        def _fetch_instances(self):
            pass
            for i in range(len(self.fields)):
                pass
                self.fields[i]._fetch_instances()



    class AmbientHaProperty(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(ThiefMis.AmbientHaProperty, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.radius = self._io.read_s4le()
            self.volume = self._io.read_s4le()
            self.flags = self._io.read_u4le()
            self.schema = (KaitaiStream.bytes_terminate(self._io.read_bytes(16), 0, False)).decode(u"ASCII")
            self.aux = []
            for i in range(2):
                self.aux.append((KaitaiStream.bytes_terminate(self._io.read_bytes(16), 0, False)).decode(u"ASCII"))



        def _fetch_instances(self):
            pass
            for i in range(len(self.aux)):
                pass



    class AnimLightProperty(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(ThiefMis.AnimLightProperty, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.unknown1 = self._io.read_s4le()
            self.offset = ThiefMis.Vec3(self._io, self, self._root)
            self.unknown2 = self._io.read_bytes(4)
            self.cellindex = self._io.read_s2le()
            self.hitcells = self._io.read_s2le()
            self.lightnum = self._io.read_s2le()
            self.mode = self._io.read_s2le()
            self.brightentime = self._io.read_s4le()
            self.dimtime = self._io.read_s4le()
            self.minbrightness = self._io.read_f4le()
            self.maxbrightness = self._io.read_f4le()
            self.unknown3 = self._io.read_s4le()
            self.rising = self._io.read_bits_int_be(32)
            self.countdown = self._io.read_s4le()
            self.inactive = self._io.read_bits_int_be(32)
            self.radius = self._io.read_f4le()
            self.unknown4 = self._io.read_s4le()


        def _fetch_instances(self):
            pass
            self.offset._fetch_instances()


    class Cell(KaitaiStruct):
        def __init__(self, is_rgb, _io, _parent=None, _root=None):
            super(ThiefMis.Cell, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.is_rgb = is_rgb
            self._read()

        def _read(self):
            self.header = ThiefMis.CellHeader(self._io, self, self._root)
            self.vertices = []
            for i in range(self.header.num_vertices):
                self.vertices.append(ThiefMis.Vec3(self._io, self, self._root))

            self.polys = []
            for i in range(self.header.num_polys):
                self.polys.append(ThiefMis.Poly((self.polys[-1].end_offset if len(self.polys) != 0 else 0), self._io, self, self._root))

            self.render_polys = []
            for i in range(self.header.num_render_polys):
                self.render_polys.append(ThiefMis.RenderPoly(i, self._io, self, self._root))

            self.num_indices = self._io.read_u4le()
            self.indices = []
            for i in range(self.num_indices):
                self.indices.append(self._io.read_u1())

            self.planes = []
            for i in range(self.header.num_planes):
                self.planes.append(ThiefMis.Plane(self._io, self, self._root))

            self.anim_lights = []
            for i in range(self.header.num_anim_lights):
                self.anim_lights.append(self._io.read_u2le())

            self.light_list = []
            for i in range(self.header.num_render_polys):
                self.light_list.append(ThiefMis.LightmapInfo(self._io, self, self._root))

            self.lightmaps = []
            for i in range(self.header.num_render_polys):
                self.lightmaps.append(ThiefMis.Lightmap(self.light_list[i], self.is_rgb, self._io, self, self._root))

            self.num_light_indices = self._io.read_u4le()
            self.light_indices = []
            for i in range(self.num_light_indices):
                self.light_indices.append(self._io.read_u2le())



        def _fetch_instances(self):
            pass
            self.header._fetch_instances()
            for i in range(len(self.vertices)):
                pass
                self.vertices[i]._fetch_instances()

            for i in range(len(self.polys)):
                pass
                self.polys[i]._fetch_instances()

            for i in range(len(self.render_polys)):
                pass
                self.render_polys[i]._fetch_instances()

            for i in range(len(self.indices)):
                pass

            for i in range(len(self.planes)):
                pass
                self.planes[i]._fetch_instances()

            for i in range(len(self.anim_lights)):
                pass

            for i in range(len(self.light_list)):
                pass
                self.light_list[i]._fetch_instances()

            for i in range(len(self.lightmaps)):
                pass
                self.lightmaps[i]._fetch_instances()

            for i in range(len(self.light_indices)):
                pass



    class CellHeader(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(ThiefMis.CellHeader, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.num_vertices = self._io.read_u1()
            self.num_polys = self._io.read_u1()
            self.num_render_polys = self._io.read_u1()
            self.num_portal_polys = self._io.read_u1()
            self.num_planes = self._io.read_u1()
            self.medium = self._io.read_u1()
            self.flags = self._io.read_u1()
            self.portal_vertex_list = self._io.read_s4le()
            self.num_vlist = self._io.read_u2le()
            self.num_anim_lights = self._io.read_u1()
            self.motion_index = self._io.read_u1()
            self.sphere_center = ThiefMis.Vec3(self._io, self, self._root)
            self.sphere_radius = self._io.read_f4le()


        def _fetch_instances(self):
            pass
            self.sphere_center._fetch_instances()


    class CreatureProperty(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(ThiefMis.CreatureProperty, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.type = KaitaiStream.resolve_enum(ThiefMis.Creaturetype, self._io.read_u4le())


        def _fetch_instances(self):
            pass


    class Entry(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(ThiefMis.Entry, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.name = (KaitaiStream.bytes_terminate(self._io.read_bytes(12), 0, False)).decode(u"ASCII")
            self.offset = self._io.read_u4le()
            self.size = self._io.read_u4le()


        def _fetch_instances(self):
            pass
            _ = self.section
            if hasattr(self, '_m_section'):
                pass
                self._m_section._fetch_instances()


        @property
        def content(self):
            if hasattr(self, '_m_content'):
                return self._m_content

            if self.section.is_property == False:
                pass
                self._m_content = self.section.content

            return getattr(self, '_m_content', None)

        @property
        def properties(self):
            if hasattr(self, '_m_properties'):
                return self._m_properties

            if self.section.is_property:
                pass
                self._m_properties = self.section.property_content.properties

            return getattr(self, '_m_properties', None)

        @property
        def property_name(self):
            if hasattr(self, '_m_property_name'):
                return self._m_property_name

            self._m_property_name = self.section.property_name
            return getattr(self, '_m_property_name', None)

        @property
        def section(self):
            if hasattr(self, '_m_section'):
                return self._m_section

            io = self._root._io
            _pos = io.pos()
            io.seek(self.offset)
            self._m_section = ThiefMis.Section(self.size, io, self, self._root)
            io.seek(_pos)
            return getattr(self, '_m_section', None)

        @property
        def version(self):
            if hasattr(self, '_m_version'):
                return self._m_version

            self._m_version = self.section.version
            return getattr(self, '_m_version', None)


    class ExtraLightProperty(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(ThiefMis.ExtraLightProperty, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.factor = self._io.read_f4le()
            self.isadditive = self._io.read_bits_int_be(32)


        def _fetch_instances(self):
            pass


    class FamilySection(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(ThiefMis.FamilySection, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.string_size = self._io.read_u4le()
            self.num_strings = self._io.read_u4le()
            self.strings = []
            for i in range(self.num_strings):
                self.strings.append((KaitaiStream.bytes_terminate(self._io.read_bytes(self.string_size), 0, False)).decode(u"ASCII"))



        def _fetch_instances(self):
            pass
            for i in range(len(self.strings)):
                pass



    class LightColProperty(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(ThiefMis.LightColProperty, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.hue = self._io.read_f4le()
            self.saturation = self._io.read_f4le()


        def _fetch_instances(self):
            pass


    class LightProperty(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(ThiefMis.LightProperty, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.brightness = self._io.read_f4le()
            self.offset = ThiefMis.Vec3(self._io, self, self._root)
            self.radius = self._io.read_f4le()


        def _fetch_instances(self):
            pass
            self.offset._fetch_instances()


    class Lightmap(KaitaiStruct):
        def __init__(self, light, is_rgb, _io, _parent=None, _root=None):
            super(ThiefMis.Lightmap, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.light = light
            self.is_rgb = is_rgb
            self._read()

        def _read(self):
            self.num_lights = ThiefMis.Popcount(self.light.anim_light_bitmask, self._io, self, self._root)
            self.data = []
            for i in range((self.light.width * self.light.height) * (1 + self.num_lights.c)):
                _on = self.is_rgb
                if _on == False:
                    pass
                    self.data.append(self._io.read_u1())
                elif _on == True:
                    pass
                    self.data.append(self._io.read_u2le())



        def _fetch_instances(self):
            pass
            self.num_lights._fetch_instances()
            for i in range(len(self.data)):
                pass
                _on = self.is_rgb
                if _on == False:
                    pass
                elif _on == True:
                    pass



    class LightmapInfo(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(ThiefMis.LightmapInfo, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.u_base = self._io.read_s2le()
            self.v_base = self._io.read_s2le()
            self.padded_width = self._io.read_s2le()
            self.height = self._io.read_u1()
            self.width = self._io.read_u1()
            self.data_ptr = self._io.read_u4le()
            self.dynamic_light_ptr = self._io.read_u4le()
            self.anim_light_bitmask = self._io.read_u4le()


        def _fetch_instances(self):
            pass


    class MaterialProperty(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(ThiefMis.MaterialProperty, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.value = self._io.read_u4le()
            self.tags = (KaitaiStream.bytes_terminate(self._io.read_bytes(252), 0, False)).decode(u"ASCII")


        def _fetch_instances(self):
            pass


    class MultibrushSection(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(ThiefMis.MultibrushSection, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.len = self._io.read_u4le()
            self.a = ThiefMis.Varstr(self._io, self, self._root)
            self.b = self._io.read_u4le()
            self.c = ThiefMis.Varstr(self._io, self, self._root)


        def _fetch_instances(self):
            pass
            self.a._fetch_instances()
            self.c._fetch_instances()


    class Obj(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(ThiefMis.Obj, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.id = self._io.read_s4le()
            self.name = ThiefMis.Varstr(self._io, self, self._root)


        def _fetch_instances(self):
            pass
            self.name._fetch_instances()


    class ObjectMapSection(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(ThiefMis.ObjectMapSection, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.objects = []
            i = 0
            while not self._io.is_eof():
                self.objects.append(ThiefMis.Obj(self._io, self, self._root))
                i += 1



        def _fetch_instances(self):
            pass
            for i in range(len(self.objects)):
                pass
                self.objects[i]._fetch_instances()



    class ParticleGroupProperty(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(ThiefMis.ParticleGroupProperty, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.unknown1 = []
            for i in range(10):
                self.unknown1.append(self._io.read_s4le())

            self.type = self._io.read_u4le()
            self.motion = self._io.read_u4le()
            self.animation = self._io.read_u4le()
            self.unknown2 = []
            for i in range(2):
                self.unknown2.append(self._io.read_s4le())

            self.num_particles = self._io.read_u4le()
            self.unknown3 = []
            for i in range(6):
                self.unknown3.append(self._io.read_s4le())

            self.velocity = ThiefMis.Vec3(self._io, self, self._root)
            self.gravity = ThiefMis.Vec3(self._io, self, self._root)
            self.colors = []
            for i in range(3):
                self.colors.append(self._io.read_u1())

            self.alpha = self._io.read_u1()


        def _fetch_instances(self):
            pass
            for i in range(len(self.unknown1)):
                pass

            for i in range(len(self.unknown2)):
                pass

            for i in range(len(self.unknown3)):
                pass

            self.velocity._fetch_instances()
            self.gravity._fetch_instances()
            for i in range(len(self.colors)):
                pass



    class PhysDimsProperty(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(ThiefMis.PhysDimsProperty, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.radius = []
            for i in range(2):
                self.radius.append(self._io.read_f4le())

            self.offset = []
            for i in range(2):
                self.offset.append(ThiefMis.Vec3(self._io, self, self._root))

            self.size = ThiefMis.Vec3(self._io, self, self._root)
            self.pointterrain = self._io.read_bits_int_be(32)


        def _fetch_instances(self):
            pass
            for i in range(len(self.radius)):
                pass

            for i in range(len(self.offset)):
                pass
                self.offset[i]._fetch_instances()

            self.size._fetch_instances()


    class Plane(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(ThiefMis.Plane, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.normal = ThiefMis.Vec3(self._io, self, self._root)
            self.distance = self._io.read_f4le()


        def _fetch_instances(self):
            pass
            self.normal._fetch_instances()


    class Poly(KaitaiStruct):
        def __init__(self, offset, _io, _parent=None, _root=None):
            super(ThiefMis.Poly, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.offset = offset
            self._read()

        def _read(self):
            self.flags = self._io.read_u1()
            self.num_vertices = self._io.read_u1()
            self.planeid = self._io.read_u1()
            self.clut_id = self._io.read_u1()
            self.destination = self._io.read_u2le()
            self.motion_index = self._io.read_u1()
            self.padding = self._io.read_u1()


        def _fetch_instances(self):
            pass

        @property
        def end_offset(self):
            if hasattr(self, '_m_end_offset'):
                return self._m_end_offset

            self._m_end_offset = self.offset + self.num_vertices
            return getattr(self, '_m_end_offset', None)


    class Popcount(KaitaiStruct):
        """
        .. seealso::
           Source - https://graphics.stanford.edu/~seander/bithacks.html#CountBitsSetNaive
        """
        def __init__(self, v, _io, _parent=None, _root=None):
            super(ThiefMis.Popcount, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.v = v
            self._read()

        def _read(self):
            self.steps = []
            i = 0
            while True:
                _ = ThiefMis.PopcountStep((self.steps[-1].interm_c if len(self.steps) != 0 else 0), (self.steps[-1].interm_v if len(self.steps) != 0 else self.v), self._io, self, self._root)
                self.steps.append(_)
                if _.interm_v == 0:
                    break
                i += 1


        def _fetch_instances(self):
            pass
            for i in range(len(self.steps)):
                pass
                self.steps[i]._fetch_instances()


        @property
        def c(self):
            if hasattr(self, '_m_c'):
                return self._m_c

            self._m_c = self.steps[-1].interm_c
            return getattr(self, '_m_c', None)


    class PopcountStep(KaitaiStruct):
        def __init__(self, prev_c, prev_v, _io, _parent=None, _root=None):
            super(ThiefMis.PopcountStep, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.prev_c = prev_c
            self.prev_v = prev_v
            self._read()

        def _read(self):
            pass


        def _fetch_instances(self):
            pass

        @property
        def interm_c(self):
            if hasattr(self, '_m_interm_c'):
                return self._m_interm_c

            self._m_interm_c = self.prev_c + (self.prev_v & 1)
            return getattr(self, '_m_interm_c', None)

        @property
        def interm_v(self):
            if hasattr(self, '_m_interm_v'):
                return self._m_interm_v

            self._m_interm_v = self.prev_v >> 1
            return getattr(self, '_m_interm_v', None)


    class PositionProperty(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(ThiefMis.PositionProperty, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.position = ThiefMis.Vec3(self._io, self, self._root)
            self.cell = self._io.read_bytes(2)
            if not self.cell == b"\xFF\xFF":
                raise kaitaistruct.ValidationNotEqualError(b"\xFF\xFF", self.cell, self._io, u"/types/position_property/seq/1")
            self.zero = self._io.read_bytes(2)
            if not self.zero == b"\xFF\xFF":
                raise kaitaistruct.ValidationNotEqualError(b"\xFF\xFF", self.zero, self._io, u"/types/position_property/seq/2")
            self.facing = ThiefMis.S2vec3(self._io, self, self._root)


        def _fetch_instances(self):
            pass
            self.position._fetch_instances()
            self.facing._fetch_instances()


    class Property(KaitaiStruct):
        def __init__(self, name, _io, _parent=None, _root=None):
            super(ThiefMis.Property, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.name = name
            self._read()

        def _read(self):
            self.id = self._io.read_u4le()
            self.size = self._io.read_u4le()
            _on = self.name
            if _on == u"AmbientHa":
                pass
                self._raw_value = self._io.read_bytes(self.size)
                _io__raw_value = KaitaiStream(BytesIO(self._raw_value))
                self.value = ThiefMis.AmbientHaProperty(_io__raw_value, self, self._root)
            elif _on == u"AnimLight":
                pass
                self._raw_value = self._io.read_bytes(self.size)
                _io__raw_value = KaitaiStream(BytesIO(self._raw_value))
                self.value = ThiefMis.AnimLightProperty(_io__raw_value, self, self._root)
            elif _on == u"Book":
                pass
                self._raw_value = self._io.read_bytes(self.size)
                _io__raw_value = KaitaiStream(BytesIO(self._raw_value))
                self.value = ThiefMis.Varstr(_io__raw_value, self, self._root)
            elif _on == u"BookArt":
                pass
                self._raw_value = self._io.read_bytes(self.size)
                _io__raw_value = KaitaiStream(BytesIO(self._raw_value))
                self.value = ThiefMis.Varstr(_io__raw_value, self, self._root)
            elif _on == u"Class Tag":
                pass
                self._raw_value = self._io.read_bytes(self.size)
                _io__raw_value = KaitaiStream(BytesIO(self._raw_value))
                self.value = ThiefMis.MaterialProperty(_io__raw_value, self, self._root)
            elif _on == u"Creature":
                pass
                self._raw_value = self._io.read_bytes(self.size)
                _io__raw_value = KaitaiStream(BytesIO(self._raw_value))
                self.value = ThiefMis.CreatureProperty(_io__raw_value, self, self._root)
            elif _on == u"DonorType":
                pass
                self.value = self._io.read_s4le()
            elif _on == u"ExtraLigh":
                pass
                self._raw_value = self._io.read_bytes(self.size)
                _io__raw_value = KaitaiStream(BytesIO(self._raw_value))
                self.value = ThiefMis.ExtraLightProperty(_io__raw_value, self, self._root)
            elif _on == u"HackText":
                pass
                self._raw_value = self._io.read_bytes(self.size)
                _io__raw_value = KaitaiStream(BytesIO(self._raw_value))
                self.value = ThiefMis.Varstr(_io__raw_value, self, self._root)
            elif _on == u"HasRefs":
                pass
                self.value = self._io.read_bits_int_be(32)
            elif _on == u"HitPoints":
                pass
                self.value = self._io.read_u4le()
            elif _on == u"Light":
                pass
                self._raw_value = self._io.read_bytes(self.size)
                _io__raw_value = KaitaiStream(BytesIO(self._raw_value))
                self.value = ThiefMis.LightProperty(_io__raw_value, self, self._root)
            elif _on == u"LightColo":
                pass
                self._raw_value = self._io.read_bytes(self.size)
                _io__raw_value = KaitaiStream(BytesIO(self._raw_value))
                self.value = ThiefMis.LightColProperty(_io__raw_value, self, self._root)
            elif _on == u"Locked":
                pass
                self.value = self._io.read_bits_int_be(32)
            elif _on == u"MAX_HP":
                pass
                self.value = self._io.read_u4le()
            elif _on == u"Material ":
                pass
                self._raw_value = self._io.read_bytes(self.size)
                _io__raw_value = KaitaiStream(BytesIO(self._raw_value))
                self.value = ThiefMis.MaterialProperty(_io__raw_value, self, self._root)
            elif _on == u"ModelName":
                pass
                self._raw_value = self._io.read_bytes(self.size)
                _io__raw_value = KaitaiStream(BytesIO(self._raw_value))
                self.value = ThiefMis.Str16(_io__raw_value, self, self._root)
            elif _on == u"ParticleG":
                pass
                self._raw_value = self._io.read_bytes(self.size)
                _io__raw_value = KaitaiStream(BytesIO(self._raw_value))
                self.value = ThiefMis.ParticleGroupProperty(_io__raw_value, self, self._root)
            elif _on == u"PhysDims":
                pass
                self._raw_value = self._io.read_bytes(self.size)
                _io__raw_value = KaitaiStream(BytesIO(self._raw_value))
                self.value = ThiefMis.PhysDimsProperty(_io__raw_value, self, self._root)
            elif _on == u"Position":
                pass
                self._raw_value = self._io.read_bytes(self.size)
                _io__raw_value = KaitaiStream(BytesIO(self._raw_value))
                self.value = ThiefMis.PositionProperty(_io__raw_value, self, self._root)
            elif _on == u"QBName":
                pass
                self._raw_value = self._io.read_bytes(self.size)
                _io__raw_value = KaitaiStream(BytesIO(self._raw_value))
                self.value = ThiefMis.Varstr(_io__raw_value, self, self._root)
            elif _on == u"RenderTyp":
                pass
                self.value = self._io.read_u4le()
            elif _on == u"RepConten":
                pass
                self._raw_value = self._io.read_bytes(self.size)
                _io__raw_value = KaitaiStream(BytesIO(self._raw_value))
                self.value = ThiefMis.RepContentProperty(_io__raw_value, self, self._root)
            elif _on == u"RepHacked":
                pass
                self._raw_value = self._io.read_bytes(self.size)
                _io__raw_value = KaitaiStream(BytesIO(self._raw_value))
                self.value = ThiefMis.RepContentProperty(_io__raw_value, self, self._root)
            elif _on == u"Scale":
                pass
                self._raw_value = self._io.read_bytes(self.size)
                _io__raw_value = KaitaiStream(BytesIO(self._raw_value))
                self.value = ThiefMis.Vec3(_io__raw_value, self, self._root)
            elif _on == u"Scripts":
                pass
                self._raw_value = self._io.read_bytes(self.size)
                _io__raw_value = KaitaiStream(BytesIO(self._raw_value))
                self.value = ThiefMis.ScriptsProperty(_io__raw_value, self, self._root)
            elif _on == u"SpchVoice":
                pass
                self._raw_value = self._io.read_bytes(self.size)
                _io__raw_value = KaitaiStream(BytesIO(self._raw_value))
                self.value = ThiefMis.SpeechVoiceProperty(_io__raw_value, self, self._root)
            elif _on == u"Spotlight":
                pass
                self._raw_value = self._io.read_bytes(self.size)
                _io__raw_value = KaitaiStream(BytesIO(self._raw_value))
                self.value = ThiefMis.SpotlightProperty(_io__raw_value, self, self._root)
            elif _on == u"StackCoun":
                pass
                self.value = self._io.read_s4le()
            elif _on == u"SymName":
                pass
                self._raw_value = self._io.read_bytes(self.size)
                _io__raw_value = KaitaiStream(BytesIO(self._raw_value))
                self.value = ThiefMis.Varstr(_io__raw_value, self, self._root)
            elif _on == u"UseMsg":
                pass
                self._raw_value = self._io.read_bytes(self.size)
                _io__raw_value = KaitaiStream(BytesIO(self._raw_value))
                self.value = ThiefMis.Varstr(_io__raw_value, self, self._root)
            elif _on == u"WaterColo":
                pass
                self._raw_value = self._io.read_bytes(self.size)
                _io__raw_value = KaitaiStream(BytesIO(self._raw_value))
                self.value = ThiefMis.WaterColorProperty(_io__raw_value, self, self._root)
            else:
                pass
                self.value = self._io.read_bytes(self.size)


        def _fetch_instances(self):
            pass
            _on = self.name
            if _on == u"AmbientHa":
                pass
                self.value._fetch_instances()
            elif _on == u"AnimLight":
                pass
                self.value._fetch_instances()
            elif _on == u"Book":
                pass
                self.value._fetch_instances()
            elif _on == u"BookArt":
                pass
                self.value._fetch_instances()
            elif _on == u"Class Tag":
                pass
                self.value._fetch_instances()
            elif _on == u"Creature":
                pass
                self.value._fetch_instances()
            elif _on == u"DonorType":
                pass
            elif _on == u"ExtraLigh":
                pass
                self.value._fetch_instances()
            elif _on == u"HackText":
                pass
                self.value._fetch_instances()
            elif _on == u"HasRefs":
                pass
            elif _on == u"HitPoints":
                pass
            elif _on == u"Light":
                pass
                self.value._fetch_instances()
            elif _on == u"LightColo":
                pass
                self.value._fetch_instances()
            elif _on == u"Locked":
                pass
            elif _on == u"MAX_HP":
                pass
            elif _on == u"Material ":
                pass
                self.value._fetch_instances()
            elif _on == u"ModelName":
                pass
                self.value._fetch_instances()
            elif _on == u"ParticleG":
                pass
                self.value._fetch_instances()
            elif _on == u"PhysDims":
                pass
                self.value._fetch_instances()
            elif _on == u"Position":
                pass
                self.value._fetch_instances()
            elif _on == u"QBName":
                pass
                self.value._fetch_instances()
            elif _on == u"RenderTyp":
                pass
            elif _on == u"RepConten":
                pass
                self.value._fetch_instances()
            elif _on == u"RepHacked":
                pass
                self.value._fetch_instances()
            elif _on == u"Scale":
                pass
                self.value._fetch_instances()
            elif _on == u"Scripts":
                pass
                self.value._fetch_instances()
            elif _on == u"SpchVoice":
                pass
                self.value._fetch_instances()
            elif _on == u"Spotlight":
                pass
                self.value._fetch_instances()
            elif _on == u"StackCoun":
                pass
            elif _on == u"SymName":
                pass
                self.value._fetch_instances()
            elif _on == u"UseMsg":
                pass
                self.value._fetch_instances()
            elif _on == u"WaterColo":
                pass
                self.value._fetch_instances()
            else:
                pass


    class PropertySection(KaitaiStruct):
        def __init__(self, name, _io, _parent=None, _root=None):
            super(ThiefMis.PropertySection, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.name = name
            self._read()

        def _read(self):
            self.properties = []
            i = 0
            while not self._io.is_eof():
                self.properties.append(ThiefMis.Property(self.name, self._io, self, self._root))
                i += 1



        def _fetch_instances(self):
            pass
            for i in range(len(self.properties)):
                pass
                self.properties[i]._fetch_instances()



    class RenderPoly(KaitaiStruct):
        def __init__(self, poly_index, _io, _parent=None, _root=None):
            super(ThiefMis.RenderPoly, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.poly_index = poly_index
            self._read()

        def _read(self):
            self.tex_u = ThiefMis.Vec3(self._io, self, self._root)
            self.tex_v = ThiefMis.Vec3(self._io, self, self._root)
            self.u_base = self._io.read_u2le()
            self.v_base = self._io.read_u2le()
            self.texture_id = self._io.read_u1()
            self.texture_anchor = self._io.read_u1()
            self.cached_surface = self._io.read_u2le()
            self.texture_mag = self._io.read_f4le()
            self.center = ThiefMis.Vec3(self._io, self, self._root)


        def _fetch_instances(self):
            pass
            self.tex_u._fetch_instances()
            self.tex_v._fetch_instances()
            self.center._fetch_instances()

        @property
        def anchor_vertex(self):
            if hasattr(self, '_m_anchor_vertex'):
                return self._m_anchor_vertex

            self._m_anchor_vertex = self._parent.vertices[self.texture_anchor]
            return getattr(self, '_m_anchor_vertex', None)

        @property
        def poly(self):
            if hasattr(self, '_m_poly'):
                return self._m_poly

            self._m_poly = self._parent.polys[self.poly_index]
            return getattr(self, '_m_poly', None)


    class RepContentProperty(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(ThiefMis.RepContentProperty, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.name = []
            for i in range(6):
                self.name.append((KaitaiStream.bytes_terminate(self._io.read_bytes(64), 0, False)).decode(u"ASCII"))



        def _fetch_instances(self):
            pass
            for i in range(len(self.name)):
                pass



    class RoomEaxSection(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(ThiefMis.RoomEaxSection, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.num_items = self._io.read_u4le()
            self.items = []
            for i in range(self.num_items):
                self.items.append(self._io.read_u4le())



        def _fetch_instances(self):
            pass
            for i in range(len(self.items)):
                pass



    class S2vec3(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(ThiefMis.S2vec3, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.x = self._io.read_s2le()
            self.y = self._io.read_s2le()
            self.z = self._io.read_s2le()


        def _fetch_instances(self):
            pass


    class ScriptsProperty(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(ThiefMis.ScriptsProperty, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.scripts = []
            for i in range(4):
                self.scripts.append((KaitaiStream.bytes_terminate(self._io.read_bytes(32), 0, False)).decode(u"ASCII"))

            self.dontinherit = self._io.read_bits_int_be(32)


        def _fetch_instances(self):
            pass
            for i in range(len(self.scripts)):
                pass



    class Section(KaitaiStruct):
        def __init__(self, content_size, _io, _parent=None, _root=None):
            super(ThiefMis.Section, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.content_size = content_size
            self._read()

        def _read(self):
            self.name = (KaitaiStream.bytes_terminate(self._io.read_bytes(12), 0, False)).decode(u"ASCII")
            self.version = ThiefMis.Version(self._io, self, self._root)
            self.pad = self._io.read_u4le()
            if self.is_property == False:
                pass
                _on = self.name
                if _on == u"FAMILY":
                    pass
                    self._raw_content = self._io.read_bytes(self.content_size)
                    _io__raw_content = KaitaiStream(BytesIO(self._raw_content))
                    self.content = ThiefMis.FamilySection(_io__raw_content, self, self._root)
                elif _on == u"OBJ_MAP":
                    pass
                    self._raw_content = self._io.read_bytes(self.content_size)
                    _io__raw_content = KaitaiStream(BytesIO(self._raw_content))
                    self.content = ThiefMis.ObjectMapSection(_io__raw_content, self, self._root)
                elif _on == u"ROOM_EAX":
                    pass
                    self._raw_content = self._io.read_bytes(self.content_size)
                    _io__raw_content = KaitaiStream(BytesIO(self._raw_content))
                    self.content = ThiefMis.RoomEaxSection(_io__raw_content, self, self._root)
                elif _on == u"TXLIST":
                    pass
                    self._raw_content = self._io.read_bytes(self.content_size)
                    _io__raw_content = KaitaiStream(BytesIO(self._raw_content))
                    self.content = ThiefMis.TxListSection(_io__raw_content, self, self._root)
                elif _on == u"WR":
                    pass
                    self._raw_content = self._io.read_bytes(self.content_size)
                    _io__raw_content = KaitaiStream(BytesIO(self._raw_content))
                    self.content = ThiefMis.WrSection(False, _io__raw_content, self, self._root)
                elif _on == u"WRRGB":
                    pass
                    self._raw_content = self._io.read_bytes(self.content_size)
                    _io__raw_content = KaitaiStream(BytesIO(self._raw_content))
                    self.content = ThiefMis.WrSection(True, _io__raw_content, self, self._root)
                else:
                    pass
                    self.content = self._io.read_bytes(self.content_size)

            if self.is_property:
                pass
                self._raw_property_content = self._io.read_bytes(self.content_size)
                _io__raw_property_content = KaitaiStream(BytesIO(self._raw_property_content))
                self.property_content = ThiefMis.PropertySection(self.property_name, _io__raw_property_content, self, self._root)



        def _fetch_instances(self):
            pass
            self.version._fetch_instances()
            if self.is_property == False:
                pass
                _on = self.name
                if _on == u"FAMILY":
                    pass
                    self.content._fetch_instances()
                elif _on == u"OBJ_MAP":
                    pass
                    self.content._fetch_instances()
                elif _on == u"ROOM_EAX":
                    pass
                    self.content._fetch_instances()
                elif _on == u"TXLIST":
                    pass
                    self.content._fetch_instances()
                elif _on == u"WR":
                    pass
                    self.content._fetch_instances()
                elif _on == u"WRRGB":
                    pass
                    self.content._fetch_instances()
                else:
                    pass

            if self.is_property:
                pass
                self.property_content._fetch_instances()


        @property
        def is_property(self):
            if hasattr(self, '_m_is_property'):
                return self._m_is_property

            self._m_is_property = self.name[0:2] == u"P$"
            return getattr(self, '_m_is_property', None)

        @property
        def property_name(self):
            if hasattr(self, '_m_property_name'):
                return self._m_property_name

            if self.is_property:
                pass
                self._m_property_name = self.name[2:12]

            return getattr(self, '_m_property_name', None)


    class SpeechVoiceProperty(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(ThiefMis.SpeechVoiceProperty, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.label = (KaitaiStream.bytes_terminate(self._io.read_bytes(16), 0, False)).decode(u"ASCII")


        def _fetch_instances(self):
            pass


    class SpotlightProperty(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(ThiefMis.SpotlightProperty, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.inner = self._io.read_f4le()
            self.outer = self._io.read_f4le()
            self.distance = self._io.read_f4le()


        def _fetch_instances(self):
            pass


    class Str16(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(ThiefMis.Str16, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.str = (KaitaiStream.bytes_terminate(self._io.read_bytes(16), 0, False)).decode(u"ASCII")


        def _fetch_instances(self):
            pass


    class Tex(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(ThiefMis.Tex, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.flags = self._io.read_u1()
            self.family_id = self._io.read_u1()
            self.pad = self._io.read_u2le()
            self.name = (KaitaiStream.bytes_terminate(self._io.read_bytes(16), 0, False)).decode(u"ASCII")


        def _fetch_instances(self):
            pass

        @property
        def family(self):
            if hasattr(self, '_m_family'):
                return self._m_family

            if self.family_id > 0:
                pass
                self._m_family = self._parent.families[self.family_id - 1]

            return getattr(self, '_m_family', None)


    class Toc(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(ThiefMis.Toc, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.num_entries = self._io.read_u4le()
            self.entries = []
            for i in range(self.num_entries):
                self.entries.append(ThiefMis.Entry(self._io, self, self._root))



        def _fetch_instances(self):
            pass
            for i in range(len(self.entries)):
                pass
                self.entries[i]._fetch_instances()



    class TxListSection(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(ThiefMis.TxListSection, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.length = self._io.read_u4le()
            self.num_textures = self._io.read_u4le()
            self.num_families = self._io.read_u4le()
            self.families = []
            for i in range(self.num_families):
                self.families.append((KaitaiStream.bytes_terminate(self._io.read_bytes(16), 0, False)).decode(u"ASCII"))

            self.textures = []
            for i in range(self.num_textures):
                self.textures.append(ThiefMis.Tex(self._io, self, self._root))



        def _fetch_instances(self):
            pass
            for i in range(len(self.families)):
                pass

            for i in range(len(self.textures)):
                pass
                self.textures[i]._fetch_instances()



    class Varstr(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(ThiefMis.Varstr, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.size = self._io.read_u4le()
            self.str = (KaitaiStream.bytes_terminate(self._io.read_bytes(self.size), 0, False)).decode(u"ASCII")


        def _fetch_instances(self):
            pass


    class Vec3(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(ThiefMis.Vec3, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.x = self._io.read_f4le()
            self.y = self._io.read_f4le()
            self.z = self._io.read_f4le()


        def _fetch_instances(self):
            pass


    class Version(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(ThiefMis.Version, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.major = self._io.read_u4le()
            self.minor = self._io.read_u4le()


        def _fetch_instances(self):
            pass


    class WaterColorProperty(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(ThiefMis.WaterColorProperty, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.red = self._io.read_u1()
            self.green = self._io.read_u1()
            self.blue = self._io.read_u1()
            self.zero = self._io.read_bytes(1)
            if not self.zero == b"\x00":
                raise kaitaistruct.ValidationNotEqualError(b"\x00", self.zero, self._io, u"/types/water_color_property/seq/3")
            self.alpha = self._io.read_f4le()


        def _fetch_instances(self):
            pass


    class WrSection(KaitaiStruct):
        def __init__(self, is_rgb, _io, _parent=None, _root=None):
            super(ThiefMis.WrSection, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.is_rgb = is_rgb
            self._read()

        def _read(self):
            self.len_cells = self._io.read_u4le()
            self.num_cells = self._io.read_u4le()
            self.cells = []
            for i in range(self.num_cells):
                self.cells.append(ThiefMis.Cell(self.is_rgb, self._io, self, self._root))



        def _fetch_instances(self):
            pass
            for i in range(len(self.cells)):
                pass
                self.cells[i]._fetch_instances()



    @property
    def entries(self):
        if hasattr(self, '_m_entries'):
            return self._m_entries

        self._m_entries = self.toc.entries
        return getattr(self, '_m_entries', None)

    @property
    def toc(self):
        if hasattr(self, '_m_toc'):
            return self._m_toc

        _pos = self._io.pos()
        self._io.seek(self.offset)
        self._m_toc = ThiefMis.Toc(self._io, self, self._root)
        self._io.seek(_pos)
        return getattr(self, '_m_toc', None)


