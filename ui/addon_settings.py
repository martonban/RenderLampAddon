import bpy
from bpy.types import AddonPreferences
from bpy.props import StringProperty
from .. import __package__ as base_package

class RENDERLAMP_Preferences(AddonPreferences):
    bl_idname = base_package

    filepath: StringProperty(
        name="RenderLamp .dlls",
        subtype='FILE_PATH',
    )

    def draw(self, context):
        layout = self.layout
        layout.label(text="RenderLamp")
        layout.prop(self, "filepath")