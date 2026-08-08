from .binary_sprite import Sprite, SpriteMesh, SpriteVertex, SpriteTri
import struct
import io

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


def meshes_from_sprite(data, scale):
    meshes = []
    reader = io.BytesIO(data)

    while reader.tell() < len(data):
        sprite = read_byte(reader.read)

        match sprite:
            case Sprite.SHIFTABLE_MESH:
                mesh = mesh_from_shiftable_mesh_sprite(reader.read, scale)

            case Sprite.MESH:
                mesh = mesh_from_mesh_sprite(reader.read, scale)

            case Sprite.END:
                break

            case _:
                mesh = None
                try:
                    skip_sprite(sprite, reader.read)
                except: # Invalid
                    break

        if mesh is not None:
            meshes.append(mesh)

    return meshes


def mesh_from_shiftable_mesh_sprite(read, scale):
    x = read_int(read) / scale
    y = read_int(read) / scale
    z = read_int(read) / scale

    mesh = mesh_from_mesh_sprite(read, scale)

    for index, _ in enumerate(mesh.vertices):
        mesh.vertices[index].x += x
        mesh.vertices[index].y += y
        mesh.vertices[index].z += z

    return mesh


def mesh_from_mesh_sprite(read, scale):
    mesh = SpriteMesh([], [])

    vertex_length = read_int(read)
    triangle_length = read_int(read)

    for _ in range(0, vertex_length):
        x = read_int(read) / scale
        y = read_int(read) / scale
        z = read_int(read) / scale
        mesh.vertices.append(SpriteVertex(x, y, z))

    for _ in range(0, triangle_length):
        color = read_int(read)
        a = read_int(read)
        b = read_int(read)
        c = read_int(read)
        mesh.triangles.append(SpriteTri(color, a, b, c))

    return mesh


def skip_sprite(sprite, read):
    match sprite:
        case Sprite.POLYPT:
            read(read_int(read) * STATIC_SPRITE_LENGTHS[Sprite.PT])

        case Sprite.POLYLINE:
            read(read_int(read) * STATIC_SPRITE_LENGTHS[Sprite.LINE])

        case (
            Sprite.BSPLINE2
            | Sprite.BSPLINE2_CLOSED
            | Sprite.BSPLINE3
            | Sprite.BSPLINE3_CLOSED
        ):
            read(read_int(read))  # U8s

        case Sprite.BITMAP:
            _x = read_int(read)
            _y = read_int(read)
            width = read_int(read)
            height = read_int(read)
            read(width * height * 3)

        case Sprite.TEXT | Sprite.TEXT_BOX | Sprite.TEXT_DIAMOND:
            _x = read_int(read)
            _y = read_int(read)
            while read(1) != b"\0":
                pass

        case _:
            read(STATIC_SPRITE_LENGTHS[sprite])


def read_byte(read):
    return int.from_bytes(read(1))


def read_int(read):
    return struct.unpack("<i", read(4))[0]
