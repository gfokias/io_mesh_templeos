import enum
import typing
import struct


class Sprite(enum.IntEnum):
    END = 0
    COLOR = 1
    DITHER_COLOR = 2
    THICK = 3
    PLANAR_SYMMETRY = 4
    TRANSFORM_ON = 5
    TRANSFORM_OFF = 6
    SHIFT = 7
    PT = 8
    POLYPT = 9
    LINE = 10
    POLYLINE = 11
    RECT = 12
    ROTATED_RECT = 13
    CIRCLE = 14
    ELLIPSE = 15
    POLYGON = 16
    BSPLINE2 = 17
    BSPLINE2_CLOSED = 18
    BSPLINE3 = 19
    BSPLINE3_CLOSED = 20
    FLOOD_FILL = 21
    FLOOD_FILL_NOT = 22
    BITMAP = 23
    MESH = 24
    SHIFTABLE_MESH = 25
    ARROW = 26
    TEXT = 27
    TEXT_BOX = 28
    TEXT_DIAMOND = 29


class SpriteVertex(typing.NamedTuple):
    x: int
    y: int
    z: int


class SpriteTri(typing.NamedTuple):
    color: int
    a: int
    b: int
    c: int


class SpriteMesh(typing.NamedTuple):
    vertices: [SpriteVertex]
    triangles: [SpriteTri]


STATIC_SPRITE_LENGTHS = {
    Sprite.END: 0,
    Sprite.COLOR: 1,
    Sprite.DITHER_COLOR: 2,
    Sprite.THICK: 4,
    Sprite.PLANAR_SYMMETRY: 16,
    Sprite.TRANSFORM_ON: 0,
    Sprite.TRANSFORM_OFF: 0,
    Sprite.SHIFT: 8,
    Sprite.PT: 8,
    Sprite.LINE: 16,
    Sprite.RECT: 16,
    Sprite.ROTATED_RECT: 24,
    Sprite.CIRCLE: 12,
    Sprite.ELLIPSE: 24,
    Sprite.FLOOD_FILL: 8,
    Sprite.FLOOD_FILL_NOT: 8,
    Sprite.ARROW: 16,
}
