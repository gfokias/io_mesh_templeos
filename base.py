import bpy

from bpy.props import (
    BoolProperty,
    FloatProperty,
    FloatVectorProperty,
    StringProperty,
)

from bpy_extras.io_utils import (
    ImportHelper,
    ExportHelper,
    poll_file_object_drop,
)

C_00 = 0.000
C_55 = 0.091
C_AA = 0.402
C_FF = 1.000

class AttributeBase:
    scale: FloatProperty(
        name = "Scale",
        min = 0.001, max = 1000.0,
        default = 0.1,
    )

    color_0: FloatVectorProperty(
        name = "Black",
        subtype = 'COLOR',
        min = 0.0, max = 1.0,
        default = [C_00, C_00, C_00]
    )

    color_1: FloatVectorProperty(
        name = "Blue",
        subtype = 'COLOR',
        min = 0.0, max = 1.0,
        default = [C_00, C_00, C_AA],
    )

    color_2: FloatVectorProperty(
        name = "Green",
        subtype = 'COLOR',
        default = [C_00, C_AA, C_00],
    )

    color_3: FloatVectorProperty(
        name = "Cyan",
        subtype = 'COLOR',
        default = [C_00, C_AA, C_AA],
    )

    color_4: FloatVectorProperty(
        name = "Red",
        subtype = 'COLOR',
        default = [C_AA, C_00, C_00],
    )

    color_5: FloatVectorProperty(
        name = "Purple",
        subtype = 'COLOR',
        default = [C_AA, C_00, C_AA],
    )

    color_6: FloatVectorProperty(
        name = "Brown",
        subtype = 'COLOR',
        default = [C_AA, C_55, C_00],
    )

    color_7: FloatVectorProperty(
        name = "Light Gray",
        subtype = 'COLOR',
        default = [C_AA, C_AA, C_AA],
    )

    color_8: FloatVectorProperty(
        name = "Dark Gray",
        subtype = 'COLOR',
        default = [C_55, C_55, C_55],
    )

    color_9: FloatVectorProperty(
        name = "Light Blue",
        subtype = 'COLOR',
        default = [C_AA, C_AA, C_FF],
    )

    color_10: FloatVectorProperty(
        name = "Light Green",
        subtype = 'COLOR',
        default = [C_AA, C_FF, C_AA],
    )

    color_11: FloatVectorProperty(
        name = "Light Cyan",
        subtype = 'COLOR',
        default = [C_AA, C_FF, C_FF],
    )

    color_12: FloatVectorProperty(
        name = "Light Red",
        subtype = 'COLOR',
        default = [C_FF, C_AA, C_AA],
    )

    color_13: FloatVectorProperty(
        name = "Light Purple",
        subtype = 'COLOR',
        default = [C_FF, C_AA, C_FF],
    )

    color_14: FloatVectorProperty(
        name = "Yellow",
        subtype = 'COLOR',
        default = [C_FF, C_FF, C_AA],
    )

    color_15: FloatVectorProperty(
        name = "White",
        subtype = 'COLOR',
        default = [C_FF, C_FF, C_FF],
    )

    def get_palette(self):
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

    def draw(self, context):
        self.layout.prop(self, "scale")
        self.layout.prop(self, "color_0")
        self.layout.prop(self, "color_1")
        self.layout.prop(self, "color_2")
        self.layout.prop(self, "color_3")
        self.layout.prop(self, "color_4")
        self.layout.prop(self, "color_5")
        self.layout.prop(self, "color_6")
        self.layout.prop(self, "color_7")
        self.layout.prop(self, "color_8")
        self.layout.prop(self, "color_9")
        self.layout.prop(self, "color_10")
        self.layout.prop(self, "color_11")
        self.layout.prop(self, "color_12")
        self.layout.prop(self, "color_13")
        self.layout.prop(self, "color_14")
        self.layout.prop(self, "color_15")

class ImportBase(bpy.types.Operator, ImportHelper, AttributeBase):
    def get_files(self): # todo
        return [self.filepath]

class ExportBase(bpy.types.Operator, ExportHelper, AttributeBase):
    bl_options = {'UNDO', 'PRESET'}

    scale: FloatProperty(
        name = "Scale",
        min = 0.001, max = 1000.0,
        default = 10.0,
    )

    use_selection: BoolProperty(
        name = "Selected Objects",
        description = "Export selected and visible objects only",
        default=False,
    )

    use_visible: BoolProperty(
        name='Visible Objects',
        description='Export visible objects only',
        default=False
    )

    def draw(self, context):
        self.layout.prop(self, "use_selection")
        self.layout.prop(self, "use_visible")
        super().draw(context)
