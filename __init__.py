bl_info = {
    "name": "GR format",
    "author": "G. Fokias",
    "version": (0, 0, 0),
    "location": "File > Import-Export",
    "description": "TempleOS meshes",
    "category": "Import-Export",
}

if "bpy" in locals():
    import importlib
    if "import_gr" in locals():
        importlib.reload(import_gr)
    if "export_gr" in locals():
        importlib.reload(export_gr)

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

class ImportGr(bpy.types.Operator, ImportHelper):
    """Import meshes from a TempleOS sprite."""
    bl_idname = "import_mesh.gr"
    bl_label = "Import Gr"
    bl_options = {'UNDO','PRESET'}

    filename_ext = ".gr"
    filter_glob: StringProperty(default="*.gr", options={'HIDDEN'})

    scale: FloatProperty(
        name = "Scale",
        min = 0.001, max = 1000.0,
        default = 1.0,
    )

    def draw(self, context):
        layout = self.layout
        layout.prop(self, "scale")

    def execute(self, context):
        from . import import_gr

        for file in self.files:
            import_gr.load(self, context, file, self.scale)

        return {'FINISHED'}

    def invoke(self, context, event):
        return self.invoke_popup(context)

class ExportGr(bpy.types.Operator, ExportHelper):
    """Write a TempleOS sprite."""
    bl_idname = "export_mesh.gr"
    bl_label = "Export Gr"
    bl_options = {'UNDO','PRESET'}

    scale: FloatProperty(
        name = "Scale",
        min = 0.001, max = 1000.0,
        default = 1.0,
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

    filename_ext = ".gr"
    filter_glob: StringProperty(default="*.gr", options={'HIDDEN'})

    def draw(self, context):
        layout = self.layout
        layout.prop(self, "scale")
        layout.prop(self, "use_selection")
        layout.prop(self, "use_visible")

    def execute(self, context):
        keywords = self.as_keywords()
        return {'FINISHED'}

class IO_FH_Gr(bpy.types.FileHandler):
    bl_idname = "IO_FH_Gr"
    bl_label = "Gr"
    bl_import_oprator = ImportGr.bl_idname
    bl_export_oprator = ExportGr.bl_idname
    bl_file_extensions = ".gr"

    @classmethod
    def poll_drop(self, context):
        return poll_file_object_drop(context)

def menu_func_import(self, context):
    self.layout.operator(ImportGr.bl_idname, text="Gr (.gr)")

def menu_func_export(self, context):
    self.layout.operator(ExportGr.bl_idname, text="Gr (.gr)")

def register():
    bpy.utils.register_class(ImportGr)
    bpy.utils.register_class(ExportGr)
    bpy.utils.register_class(IO_FH_Gr)
    bpy.types.TOPBAR_MT_file_import.append(menu_func_import)
    bpy.types.TOPBAR_MT_file_export.append(menu_func_export)

def unregister():
    bpy.utils.unregister_class(ImportGr)
    bpy.utils.unregister_class(ExportGr)
    bpy.utils.unregister_class(IO_FH_Gr)
    bpy.types.TOPBAR_MT_file_import.remove(menu_func_import)
    bpy.types.TOPBAR_MT_file_import.remove(menu_func_export)
