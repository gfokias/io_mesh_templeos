from . import binary_sprite_import
import bpy
from bpy_extras.io_utils import axis_conversion


def load(operator, context, file_path, palette, scale, axis_forward, axis_up):
    axis_matrix = axis_conversion(from_forward=axis_forward, from_up=axis_up).to_4x4()

    with open(file_path, "rb") as file:
        objects = create_mesh_objects_from_sprite(file.read(), palette, scale)

        if len(objects) == 0:
            operator.report({'WARNING'}, f"Could not find meshes in {file_path}")

        for object in objects:
            object.matrix_world = axis_matrix @ object.matrix_world
            context.collection.objects.link(object)


def create_mesh_objects_from_sprite(data, palette, scale):
    objects = []

    try:
        meshes = binary_sprite_import.meshes_from_sprite(data, scale)
    except:
        return []

    for mesh in meshes:
        object_mesh = bpy.data.meshes.new("Mesh")
        object_mesh.from_pydata(mesh.vertices, [], get_faces(mesh.triangles))

        materials = create_color_materials(object_mesh, palette)

        for index, face in enumerate(object_mesh.polygons):
            face.material_index = mesh.triangles[index].color

        object = bpy.data.objects.new("Mesh", object_data=object_mesh)
        objects.append(object)

    return objects


def get_faces(triangles):
    return list(map(lambda tri: (tri.a, tri.b, tri.c), triangles))


def create_color_materials(mesh, palette):
    materials = []

    for index, color in enumerate(palette):
        material = bpy.data.materials.new(f"TempleOS Texture {index}")
        material["TempleOS Index"] = index
        material.diffuse_color = [color.r, color.g, color.b, 1.0]

        mesh.materials.append(material)
        materials.append(material)

    return materials
