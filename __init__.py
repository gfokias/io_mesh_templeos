bl_info = {
    "name": "TempleOS formats",
    "author": "G. Fokias",
    "version": (0, 0, 1),
    "blender": (4, 3, 2),
    "location": "File > Import-Export",
    "description": "Import and export TempleOS meshes",
    "category": "Import-Export",
}

import bpy
from bpy.props import StringProperty
from bpy_extras.io_utils import poll_file_object_drop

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


class IO_FH_spt(bpy.types.FileHandler):
    bl_idname = "IO_FH_spt"
    bl_label = ".SPT (TempleOS)"
    bl_import_operator = ImportSprite.bl_idname
    bl_export_operator = ExportSprite.bl_idname
    bl_file_extensions = ".spt"

    @classmethod
    def poll_drop(_class, context):
        return poll_file_object_drop(context)


class IO_FH_doldoc(bpy.types.FileHandler):
    bl_idname = "IO_FH_doldoc"
    bl_label = "DolDoc (TempleOS)"
    bl_import_operator = ImportDolDoc.bl_idname
    bl_file_extensions = ".dd;.hc;.z"

    @classmethod
    def poll_drop(_class, context):
        return poll_file_object_drop(context)


classes = [
    ImportSprite,
    ExportSprite,
    ImportDolDoc,
    IO_FH_spt,
    IO_FH_doldoc,
]


def menu_func_import(self, context):
    self.layout.operator(ImportDolDoc.bl_idname, text="DolDoc (.dd/.hc/.dd.z/.hc.z)")
    self.layout.operator(ImportSprite.bl_idname, text="TempleOS Sprite (.spt)")


def menu_func_export(self, context):
    self.layout.operator(ExportSprite.bl_idname, text="TempleOS Sprite (.spt)")


def register():
    base.register()

    for c in classes:
        bpy.utils.register_class(c)

    bpy.types.TOPBAR_MT_file_import.append(menu_func_import)
    bpy.types.TOPBAR_MT_file_export.append(menu_func_export)


def unregister():
    base.unregister()

    for c in classes:
        bpy.utils.unregister_class(c)

    bpy.types.TOPBAR_MT_file_import.remove(menu_func_import)
    bpy.types.TOPBAR_MT_file_import.remove(menu_func_export)
