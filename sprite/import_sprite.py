from . import binary_sprite_import

import bpy
from bpy_extras.io_utils import axis_conversion


def load(operator, context, file_path, materials, scale, axis_forward, axis_up):
    axis_matrix = axis_conversion(from_forward=axis_forward, from_up=axis_up).to_4x4()

    with open(file_path, "rb") as file:
        objects = create_mesh_objects_from_sprite(file.read(), materials, scale)

        for object in objects:
            object.matrix_world = axis_matrix @ object.matrix_world
            context.collection.objects.link(object)


def create_mesh_objects_from_sprite(data, materials, scale):
    objects = []
    meshes = binary_sprite_import.meshes_from_sprite(data, scale)

    for mesh in meshes:
        object_mesh = bpy.data.meshes.new("Mesh")
        object_mesh.from_pydata(mesh.vertices, [], get_faces(mesh.triangles))

        for material in materials:
            object_mesh.materials.append(material)

        for index, face in enumerate(object_mesh.polygons):
            face.material_index = mesh.triangles[index].color

        object = bpy.data.objects.new("Mesh", object_data=object_mesh)
        objects.append(object)

    return objects


def get_faces(triangles):
    return list(map(lambda tri: (tri.a, tri.b, tri.c), triangles))
