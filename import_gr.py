import typing

if "bpy" in locals():
    import importlib
    if "decompress" in locals():
        importlib.reload(decompress)
    if "parse_sprite" in locals():
        importlib.reload(parse_sprite)

import bpy

FLAG_COMPRESSED = 1
FLAG_PALETTE = 2
NUM_COLORS = 12

class Color(typing.NamedTuple):
    b: int
    g: int
    r: int

DEFAULT_PALETTE = [
    Color(0x0000, 0x0000, 0x0000),
    Color(0x0000, 0x0000, 0xAAAA),
    Color(0x0000, 0xAAAA, 0x0000)
    Color(0x0000, 0xAAAA, 0xAAAA),
    Color(0xAAAA, 0x0000, 0x0000),
    Color(0xAAAA, 0x0000, 0xAAAA),
    Color(0xAAAA, 0x5555, 0x0000),
    Color(0xAAAA, 0xAAAA, 0xAAAA),
    Color(0x5555, 0x5555, 0x5555),
    Color(0x5555, 0x5555, 0xFFFF),
    Color(0x5555, 0xFFFF, 0x5555),
    Color(0x5555, 0xFFFF, 0xFFFF),
    Color(0xFFFF, 0x5555, 0x5555),
    Color(0xFFFF, 0x5555, 0xFFFF),
    Color(0xFFFF, 0xFFFF, 0x5555),
    Color(0xFFFF, 0xFFFF, 0xFFFF),
]

def load(operator, context, file_path, scale):
    """Parse a .GR file stored on file_path"""
    from . import decompress
    from . import parse_sprite

    with open(file_path, 'rb') as file:
        flags = seek_flags(file.read)

        if flags & FLAG_PALETTE:
            palette = read_palette()
        else:
            palette = DEFAULT_PALETTE

        if flags & FLAG_COMPRESSED:
            data = decompress.from_bytes(file.read())
        else:
            data = file.read()

        return parse_sprite.parse(data)

def seek_flags(read):
    """Skip all other CDC members and return flags as an int"""
    read(7 * 4)
    return struct.unpack('>i', read(4))

def read_palette(read):
    colors = []

    for _ in range(1, NUM_COLORS):
        colors.append(Color(read_short(read), read_short(read), read_short(read)))

    return colors

def read_short(read):
    struct.unpack('>s', read(2))
