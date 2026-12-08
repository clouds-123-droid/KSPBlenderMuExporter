import bpy

from bpy.types import Operator
from bpy.props import StringProperty
from bpy_extras.io_utils import ExportHelper

from .mu_writer import write_mu


class ExportMUOperator(Operator, ExportHelper):
    """Export KSP MU File"""

    bl_idname = "export_scene.mu"
    bl_label = "Export KSP MU"

    filename_ext = ".mu"

    filter_glob: StringProperty(
        default="*.mu",
        options={'HIDDEN'}
    )

    def execute(self, context):

        try:

            write_mu(self.filepath)

            self.report(
                {'INFO'},
                f"MU exported: {self.filepath}"
            )

            return {'FINISHED'}

        except Exception as e:

            self.report(
                {'ERROR'},
                str(e)
            )

            print(f"MU Export Error: {e}")

            return {'CANCELLED'}
