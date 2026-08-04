import bpy

from bpy.props import (
    BoolProperty,
    FloatProperty,
    StringProperty,
)

from bpy_extras.io_utils import (
    ImportHelper,
    ExportHelper,
    poll_file_object_drop,
)

class ImportBase(bpy.types.Operator, ImportHelper):
    scale: FloatProperty(
        name = "Scale",
        min = 0.001, max = 1000.0,
        default = 10.0,
    )

    def draw(self, context):
        layout = self.layout
        layout.prop(self, "scale")

class ExportBase(bpy.types.Operator, ExportHelper):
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
        layout = self.layout
        layout.prop(self, "scale")
        layout.prop(self, "use_selection")
        layout.prop(self, "use_visible")
