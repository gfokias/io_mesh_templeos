import struct
from . import binary_sprite_export

def save(operator, context, file_path, scale, use_selection, use_visible):
    data = get_data(operator, context, file_path, scale, use_selection, use_visible)

    with open(file_path, 'wb') as file:
        file.write(data)

    return { 'FINISHED' }

def get_data(operator, context, file_path, scale, use_selection, use_visible):
    sprite_data = b""

    if use_selection:
        objects = context.selected_objects
    else:
        objects = context.view_layer.objects

    if use_visible:
        objects = filter(lambda object: object.visible_get(), objects)

    for object in objects:
        if object.type == 'MESH':
            sprite_data += binary_sprite_export.sprite_from_mesh(object.data, scale)

    if not sprite_data:
        raise Exception("No meshes found")

    sprite_data += b'\0'
    return sprite_data

