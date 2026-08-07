bl_info = {
    "name": "TempleOS formats",
    "author": "G. Fokias",
    "version": (0, 0, 0),
    "location": "File > Import-Export",
    "description": "Import and export TempleOS meshes",
    "category": "Import-Export",
}

import bpy
from bpy.props import StringProperty

from . import base
from .sprite import import_sprite
from .sprite import export_sprite
from .doldoc import import_doldoc


class ImportSprite(base.ImportBase):
    """Import meshes from a raw TempleOS sprite."""

    module = import_sprite
    bl_idname = "import_mesh.tos_sprite"
    bl_label = "Import TempleOS sprite"
    filename_ext = ".spt"
    filter_glob: StringProperty(default="*.spt", options={'HIDDEN'})


class ExportSprite(base.ExportBase):
    """Import meshes from a raw TempleOS sprite."""

    module = export_sprite
    bl_idname = "export_mesh.tos_sprite"
    bl_label = "Export TempleOS sprite"
    filename_ext = ".spt"
    filter_glob: StringProperty(default="*.spt", options={'HIDDEN'})


class ImportDolDoc(base.ImportBase):
    """Import meshes from a DolDoc file."""

    module = import_doldoc
    bl_idname = "import_mesh.doldoc"
    bl_label = "Import DolDoc"
    filter_glob: StringProperty(default="*.dd;*.hc;*.dd.z;*.hc.z", options={'HIDDEN'})


def menu_func_import(self, context):
    self.layout.operator(ImportDolDoc.bl_idname, text="DolDoc (.dd/.hc/.dd.z/.hc.z)")
    self.layout.operator(ImportSprite.bl_idname, text="TempleOS Sprite (.spt)")


def menu_func_export(self, context):
    self.layout.operator(ExportSprite.bl_idname, text="TempleOS Sprite (.spt)")


def register():
    base.register()
    bpy.utils.register_class(ImportSprite)
    bpy.utils.register_class(ExportSprite)
    bpy.utils.register_class(ImportDolDoc)
    # bpy.utils.register_class(IO_FH_DolDoc)
    bpy.types.TOPBAR_MT_file_import.append(menu_func_import)
    bpy.types.TOPBAR_MT_file_export.append(menu_func_export)


def unregister():
    base.unregister()
    bpy.utils.unregister_class(ImportSprite)
    bpy.utils.unregister_class(ExportSprite)
    bpy.utils.unregister_class(ImportDolDoc)
    bpy.types.TOPBAR_MT_file_import.remove(menu_func_import)
    bpy.types.TOPBAR_MT_file_import.remove(menu_func_export)
