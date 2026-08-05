bl_info = {
    "name": "GR format",
    "author": "G. Fokias",
    "version": (0, 0, 0),
    "location": "File > Import-Export",
    "description": "TempleOS meshes",
    "category": "Import-Export",
}

modules = [
    'base',
    'import_sprite',
    'export_sprite',
]

if "bpy" in locals():
    import importlib

    for module in modules:
        if module in locals():
            importlib.reload(locals()[module])

import bpy
from bpy.props import StringProperty

from . import base
from .sprite import import_sprite
from .sprite import export_sprite

class ImportTOSSprite(base.ImportBase):
    """Import meshes from a raw TempleOS sprite."""
    bl_idname = "import_mesh.tos_sprite"
    bl_label = "Import TempleOS sprite"
    filename_ext = ".spt"
    filter_glob: StringProperty(default="*.spt", options={'HIDDEN'})

    def execute(self, context):
        for file in self.get_files():
            import_sprite.load(self, context, file, self.scale, self.get_palette())
        return { 'FINISHED' }

class ExportTOSSprite(base.ExportBase):
    """Import meshes from a raw TempleOS sprite."""
    bl_idname = "export_mesh.tos_sprite"
    bl_label = "Export TempleOS sprite"
    filename_ext = ".spt"
    filter_glob: StringProperty(default="*.spt", options={'HIDDEN'})

    def execute(self, context):
        return export_sprite.save(
            self,
            context,
            self.filepath,
            self.scale,
            self.use_selection,
            self.use_visible,
        )

def menu_func_import(self, context):
    self.layout.operator(ImportTOSSprite.bl_idname, text="TempleOS Sprite (.spt)")
    pass

def menu_func_export(self, context):
    self.layout.operator(ExportTOSSprite.bl_idname, text="TempleOS Sprite (.spt)")

def register():
    bpy.utils.register_class(ImportTOSSprite)
    bpy.utils.register_class(ExportTOSSprite)
    #bpy.utils.register_class(IO_FH_DolDoc)
    bpy.types.TOPBAR_MT_file_import.append(menu_func_import)
    bpy.types.TOPBAR_MT_file_export.append(menu_func_export)

def unregister():
    bpy.utils.unregister_class(ImportTOSSprite)
    bpy.utils.unregister_class(ExportTOSSprite)
    bpy.types.TOPBAR_MT_file_import.remove(menu_func_import)
    bpy.types.TOPBAR_MT_file_import.remove(menu_func_export)
