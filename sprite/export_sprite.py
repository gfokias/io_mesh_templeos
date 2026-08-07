import struct
from . import binary_sprite_export
from bpy_extras.io_utils import axis_conversion


def save(
    operator,
    context,
    file_path,
    use_selection,
    use_visible,
    scale,
    axis_forward,
    axis_up,
):
    data = get_data(context, scale, use_selection, use_visible, axis_forward, axis_up)

    with open(file_path, "wb") as file:
        file.write(data)

    return {'FINISHED'}


def get_data(context, scale, use_selection, use_visible, axis_forward, axis_up):
    sprite_data = b""
    axis_matrix = axis_conversion(to_forward=axis_forward, to_up=axis_up).to_4x4()
    axis_invert_matrix = axis_matrix.inverted()

    if use_selection:
        objects = context.selected_objects
    else:
        objects = context.view_layer.objects

    if use_visible:
        objects = filter(lambda object: object.visible_get(), objects)

    for object in objects:
        if object.type == "MESH":
            object.matrix_world = axis_matrix @ object.matrix_world

            sprite_data += binary_sprite_export.sprite_from_mesh(object.data, scale)

            object.matrix_world = axis_invert_matrix @ object.matrix_world

    if not sprite_data:
        raise Exception("No meshes found")

    sprite_data += b"\0"
    return sprite_data
