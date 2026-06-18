import bpy

class RENDERLAMP_PT_Panel(bpy.types.Panel):
    bl_label       = "RenderLamp"
    bl_idname      = "RENDERLAMP_PT_panel"
    bl_space_type  = "VIEW_3D"
    bl_region_type = "UI"
    bl_category    = "RenderLamp"

    def draw(self, context: bpy.types.Context) -> None:
        layout = self.layout
        layout.label(text="RenderLamp is ready!", icon="RENDER_STILL")
        layout.separator()
        layout.operator("renderlamp.hello", icon="CONSOLE")
