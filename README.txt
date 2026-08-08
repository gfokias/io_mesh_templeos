Import and export TempleOS meshes to Blender

To install run `make -C decompress`, then install the add-on
by compressing the directory and using Blender's interface,
or by manually copying the directory to the proper location.
(ex. `cp -r io_mesh_templeos ~/.config/blender/4.3/scripts/addons`)

Note: TempleOS uses integers for vertex positions, so meshes have
to be scaled (up on export, down on import) to retain precision.

TODO:
*Way to assign TempleOS materials without exporting and reimporting
