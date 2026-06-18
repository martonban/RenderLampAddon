import bpy
from bpy.types import Operator
from .ui import side_panel, addon_settings


class RENDERLAMP_OT_Hello(bpy.types.Operator):
    bl_idname  = "renderlamp.hello"
    bl_label   = "Say Hello"
    bl_description = "Prints a message to the Info log"

    def execute(self, context: bpy.types.Context):
        self.report({"INFO"}, "Hello from RenderLamp!")
        return {"FINISHED"}


class RENDERLAMP_OT_Preferences(Operator):
    bl_idname = "renderlamp.open_prefs"
    bl_label = "Add-on Preferences"

    def execute(self, context):
        preferences = context.preferences
        addon_prefs = preferences.addons[__package__].preferences

        info = "Path: {:s}, ".format(
            addon_prefs.filepath
        )
        self.report({'INFO'}, info)
        print(info)

        return {'FINISHED'}


# ─────────────────────────────────────────────
#  Register / Unregister
# ─────────────────────────────────────────────

_CLASSES = (
    side_panel.RENDERLAMP_PT_Panel,
    addon_settings.RENDERLAMP_Preferences,
    RENDERLAMP_OT_Hello,
    RENDERLAMP_OT_Preferences,
)


def register() -> None:
    for cls in _CLASSES:
        bpy.utils.register_class(cls)


def unregister() -> None:
    for cls in reversed(_CLASSES):
        bpy.utils.unregister_class(cls)


if __name__ == "__main__":
    register()
