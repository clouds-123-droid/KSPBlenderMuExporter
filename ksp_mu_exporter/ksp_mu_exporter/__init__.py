bl_info = {
    "name": "KSP MU Exporter",
    "author": "Kerem",
    "version": (0, 1, 0),
    "blender": (5, 3, 0),
    "location": "File > Export",
    "description": "Exports Kerbal Space Program .mu files",
    "category": "Import-Export",
}

import bpy

from .exporter import ExportMUOperator


def menu_func_export(self, context):
    self.layout.operator(
        ExportMUOperator.bl_idname,
        text="Kerbal Space Program (.mu)"
    )


classes = (
    ExportMUOperator,
)


def register():

    for cls in classes:
        bpy.utils.register_class(cls)

    bpy.types.TOPBAR_MT_file_export.append(
        menu_func_export
    )

    print("[KSP MU Exporter] Registered")


def unregister():

    bpy.types.TOPBAR_MT_file_export.remove(
        menu_func_export
    )

    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)

    print("[KSP MU Exporter] Unregistered")


if __name__ == "__main__":
    register()
