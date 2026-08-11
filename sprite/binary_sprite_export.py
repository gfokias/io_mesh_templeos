from .binary_sprite import Sprite
import bmesh
import struct


def sprite_from_mesh(mesh, location, scale):
    if mesh.vertices is None:
        return b""

    sprite_data = b""
    triangulate(mesh)

    scale_coordinate = lambda x: int(x * scale)

    sprite_data = struct.pack(
        "<Biiiii",
        Sprite.SHIFTABLE_MESH,
        *map(scale_coordinate, location),
        len(mesh.vertices),
        len(mesh.polygons),
    )

    for vertex in mesh.vertices:
        scaled_vertex = map(scale_coordinate, vertex.co)
        sprite_data += struct.pack("<iii", *scaled_vertex)

    for face in mesh.polygons:
        color = get_face_color(mesh, face)
        sprite_data += struct.pack("<iiii", color, *face.vertices)

    return sprite_data


def triangulate(mesh):
    b_mesh = bmesh.new()
    b_mesh.from_mesh(mesh)

    bmesh.ops.triangulate(b_mesh, faces=b_mesh.faces[:])
    b_mesh.to_mesh(mesh)

    b_mesh.free()


def get_face_color(mesh, face):
    if len(mesh.materials) == 0:
        return 0
    return mesh.materials[face.material_index].get("tos_index", 0)
