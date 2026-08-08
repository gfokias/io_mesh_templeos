import bpy


MATERIAL_NUM = 16


def recolor(context, palette):
    materials = get(context)

    assert len(palette) == len(materials)

    for index, color in enumerate(palette):
        materials[index].diffuse_color = [color.r, color.g, color.b, 1.0]


def get(context):
    materials = context.scene.get("tos_materials", [None] * MATERIAL_NUM)

    if None in materials:
        materials = create_materials(materials)
        context.scene["tos_materials"] = materials

    return materials


def create_materials(materials):
    for index, material in enumerate(materials):
        if material is None:
            material = bpy.data.materials.new(f"TempleOS Texture {index}")
            material["tos_index"] = index
            materials[index] = material

    return materials
