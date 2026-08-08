from . import materials
import bpy
import os

from bpy.props import (
    BoolProperty,
    CollectionProperty,
    FloatProperty,
    FloatVectorProperty,
    PointerProperty,
    StringProperty,
)

from bpy_extras.io_utils import (
    ImportHelper,
    ExportHelper,
    orientation_helper,
    poll_file_object_drop,
)

C_00 = 0.000
C_55 = 0.091
C_AA = 0.402
C_FF = 1.000


@orientation_helper(axis_forward="-Z", axis_up="-Y")
class TransformPropertyGroup(bpy.types.PropertyGroup):
    scale: FloatProperty(
        name="Scale",
        min=1.0,
        max=1000.0,
        default=100.0,
    )

    def draw(self, layout, context):
        header, body = layout.panel("TOS_transform")
        header.label(text="Transform")
        if body:
            body.prop(self, "scale")
            body.prop(self, "axis_forward")
            body.prop(self, "axis_up")

    def get(self):
        return [self.scale, self.axis_forward, self.axis_up]


class PalettePropertyGroup(bpy.types.PropertyGroup):
    color_0: FloatVectorProperty(
        name="Black",
        subtype='COLOR',
        default=[C_00, C_00, C_00],
    )

    color_1: FloatVectorProperty(
        name="Blue",
        subtype='COLOR',
        default=[C_00, C_00, C_AA],
    )

    color_2: FloatVectorProperty(
        name="Green",
        subtype='COLOR',
        default=[C_00, C_AA, C_00],
    )

    color_3: FloatVectorProperty(
        name="Cyan",
        subtype='COLOR',
        default=[C_00, C_AA, C_AA],
    )

    color_4: FloatVectorProperty(
        name="Red",
        subtype='COLOR',
        default=[C_AA, C_00, C_00],
    )

    color_5: FloatVectorProperty(
        name="Purple",
        subtype='COLOR',
        default=[C_AA, C_00, C_AA],
    )

    color_6: FloatVectorProperty(
        name="Brown",
        subtype='COLOR',
        default=[C_AA, C_55, C_00],
    )

    color_7: FloatVectorProperty(
        name="Light Gray",
        subtype='COLOR',
        default=[C_AA, C_AA, C_AA],
    )

    color_8: FloatVectorProperty(
        name="Dark Gray",
        subtype='COLOR',
        default=[C_55, C_55, C_55],
    )

    color_9: FloatVectorProperty(
        name="Light Blue",
        subtype='COLOR',
        default=[C_AA, C_AA, C_FF],
    )

    color_10: FloatVectorProperty(
        name="Light Green",
        subtype='COLOR',
        default=[C_AA, C_FF, C_AA],
    )

    color_11: FloatVectorProperty(
        name="Light Cyan",
        subtype='COLOR',
        default=[C_AA, C_FF, C_FF],
    )

    color_12: FloatVectorProperty(
        name="Light Red",
        subtype='COLOR',
        default=[C_FF, C_AA, C_AA],
    )

    color_13: FloatVectorProperty(
        name="Light Purple",
        subtype='COLOR',
        default=[C_FF, C_AA, C_FF],
    )

    color_14: FloatVectorProperty(
        name="Yellow",
        subtype='COLOR',
        default=[C_FF, C_FF, C_AA],
    )

    color_15: FloatVectorProperty(
        name="White",
        subtype='COLOR',
        default=[C_FF, C_FF, C_FF],
    )

    def get(self):
        return [
            self.color_0,
            self.color_1,
            self.color_2,
            self.color_3,
            self.color_4,
            self.color_5,
            self.color_6,
            self.color_7,
            self.color_8,
            self.color_9,
            self.color_10,
            self.color_11,
            self.color_12,
            self.color_13,
            self.color_14,
            self.color_15,
        ]

    def draw(self, layout, context):
        header, body = layout.panel("TOS_palette", default_closed=True)
        header.label(text="Palette")

        if body:
            body.prop(self, "color_0")
            body.prop(self, "color_1")
            body.prop(self, "color_2")
            body.prop(self, "color_3")
            body.prop(self, "color_4")
            body.prop(self, "color_5")
            body.prop(self, "color_6")
            body.prop(self, "color_7")
            body.prop(self, "color_8")
            body.prop(self, "color_9")
            body.prop(self, "color_10")
            body.prop(self, "color_11")
            body.prop(self, "color_12")
            body.prop(self, "color_13")
            body.prop(self, "color_14")
            body.prop(self, "color_15")


class ImportBase(bpy.types.Operator, ImportHelper):
    bl_options = {'UNDO', 'PRESET'}

    directory: bpy.props.StringProperty(
        subtype='DIR_PATH',
        options={'SKIP_SAVE', 'HIDDEN'}
    )

    files: CollectionProperty(
        name="File Path",
        type=bpy.types.OperatorFileListElement,
    )

    def execute(self, context):
        materials.recolor(context, context.scene.tos_palette.get())

        for file in self.files:
            self.module.load(
                self,
                context,
                os.path.join(self.directory, file.name),
                materials.get(context),
                *context.scene.tos_transform.get(),
            )
        return {"FINISHED"}

    def draw(self, context):
        context.scene.tos_transform.draw(self.layout, context)
        context.scene.tos_palette.draw(self.layout, context)

    def invoke(self, context, event):
        return self.invoke_popup(context)


class ExportBase(bpy.types.Operator, ExportHelper):
    bl_options = {'UNDO', 'PRESET'}

    use_selection: BoolProperty(
        name="Selected Objects",
        description="Export selected and visible objects only",
        default=False,
    )

    use_visible: BoolProperty(
        name="Visible Objects",
        description="Export visible objects only",
        default=False,
    )

    def draw(self, context):
        self.layout.prop(self, "use_selection")
        self.layout.prop(self, "use_visible")
        context.scene.tos_transform.draw(self.layout, context)

    def execute(self, context):
        materials.recolor(context, context.scene.tos_palette.get())

        return self.module.save(
            self,
            context,
            self.filepath,
            self.use_selection,
            self.use_visible,
            *context.scene.tos_transform.get(),
        )


classes = [
    TransformPropertyGroup,
    PalettePropertyGroup,
]


def register():
    for c in classes:
        bpy.utils.register_class(c)

    bpy.types.Scene.tos_transform = PointerProperty(type=TransformPropertyGroup)
    bpy.types.Scene.tos_palette = PointerProperty(type=PalettePropertyGroup)


def unregister():
    del bpy.types.Scene.tos_transform
    del bpy.types.Scene.tos_palette

    for c in classes:
        bpy.utils.unregister_class(c)
