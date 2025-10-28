# This is a generated file! Please edit source .ksy file and use kaitai-struct-compiler to rebuild
# type: ignore

import kaitaistruct
from kaitaistruct import KaitaiStruct, KaitaiStream, BytesIO


if getattr(kaitaistruct, 'API_VERSION', (0, 9)) < (0, 11):
    raise Exception("Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s" % (kaitaistruct.__version__))

class Pcx(KaitaiStruct):
    def __init__(self, _io, _parent=None, _root=None):
        super(Pcx, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self
        self._read()

    def _read(self):
        self.magic = self._io.read_bytes(1)
        if not self.magic == b"\x0A":
            raise kaitaistruct.ValidationNotEqualError(b"\x0A", self.magic, self._io, u"/seq/0")
        self.version = self._io.read_u1()
        self.encoding = self._io.read_u1()
        self.image_plane_bits = self._io.read_u1()
        self.min_x_position = self._io.read_u2le()
        self.min_y_position = self._io.read_u2le()
        self.max_x_position = self._io.read_u2le()
        self.max_y_position = self._io.read_u2le()
        self.horizontal_dpi = self._io.read_u2le()
        self.vertical_dpi = self._io.read_u2le()
        self.palette = self._io.read_bytes(48)
        self.reserved = self._io.read_u1()
        self.num_color_planes = self._io.read_u1()
        self.num_color_planes_scan_line_bytes = self._io.read_u2le()
        self.palette_mode = self._io.read_u2le()
        self.horizontal_source_res = self._io.read_u2le()
        self.vertical_source_res = self._io.read_u2le()
        self.reserved_2 = self._io.read_bytes(54)


    def _fetch_instances(self):
        pass


