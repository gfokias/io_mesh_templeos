from .binary_sprite import Sprite
import struct

def sprite_from_mesh(mesh, scale):
    if mesh.vertices is None:
        return b''

    sprite_data = b''
    vertices = mesh.vertices
    triangles = to_triangles(mesh.polygons)

    sprite_data = struct.pack('<Bii', Sprite.MESH, len(vertices), len(triangles))

    for vertex in vertices:
        sprite_data += struct.pack('<iii', *map(lambda x: int(x * scale), vertex.co))

    for tri in triangles:
        sprite_data += struct.pack('<iiii', 0, *tri) # todo: Color

    return sprite_data

def to_triangles(polygons):
    triangles = []

    for face in polygons:
        triangles += split_face(*face.vertices[:])

    return triangles

def split_face(a, b, c, *rest):
    if len(rest) == 0:
        return []
    return split_face(a, c, *rest) + [(a, b, c)]
