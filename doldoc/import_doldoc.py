import importlib
from ..decompress import decompress
from ..sprite import import_sprite

from bpy_extras.io_utils import axis_conversion

import enum
import io
import struct
import typing


class DocBin(typing.NamedTuple):
    number: int
    flags: int
    size: int
    use_count: int


DOCBIN_SIZE = 16


def load(operator, context, file_path, materials, scale, axis_forward, axis_up):
    """Parse a DolDoc stored on file_path"""
    data = get_data(file_path)

    objects = create_mesh_objects_from_doldoc(data, materials, scale)
    axis_matrix = axis_conversion(from_forward=axis_forward, from_up=axis_up).to_4x4()

    if len(objects) == 0:
        operator.report({'WARNING'}, f"Could not import meshes from {file_path}")

    for object in objects:
        object.matrix_world = axis_matrix @ object.matrix_world
        context.collection.objects.link(object)


def create_mesh_objects_from_doldoc(data, materials, scale):
    objects = []
    binary_data = get_binary_data(data)
    reader = io.BytesIO(binary_data)

    while reader.tell() < len(binary_data):
        doc_bin = read_doc_bin(reader.read)
        bin = reader.read(doc_bin.size)

        new_objects = import_sprite.create_mesh_objects_from_sprite(
            bin,
            materials,
            scale,
        )
        rename_objects(doc_bin.number, new_objects)

        objects += new_objects

    return objects


def rename_objects(number, objects):
    sprite_name = f"Sprite {number}"

    if len(objects) == 1:
        objects[0].name = sprite_name
        return

    for index, object in enumerate(objects):
        object.name = f"{sprite_name} - Mesh {index}"


def get_data(file_path):
    with open(file_path, "rb") as file:
        if is_compressed(file_path):
            return decompress.from_bytes(file.read())
        else:
            return file.read()


def is_compressed(file_path):
    return file_path[-2:].upper() == ".Z"


def get_binary_data(data):
    return data[data.find(b"\0", 1) + 1 :]


def read_doc_bin(read):
    return DocBin(*struct.unpack("<IIII", read(DOCBIN_SIZE)))
