import bpy


class UnityExportPreferences(bpy.types.AddonPreferences):
    bl_idname = __package__

    default_export_path: bpy.props.StringProperty(
        name="Default Export Path",
        description="Default directory for exported files",
        default="",
        subtype='DIR_PATH',
    )

    default_format: bpy.props.EnumProperty(
        name="Default Format",
        description="Default export format",
        items=[
            ('FBX', "FBX", "FBX format (recommended)"),
            ('OBJ', "OBJ", "OBJ format"),
        ],
        default='FBX',
    )

    show_notifications: bpy.props.BoolProperty(
        name="Show Notifications",
        description="Show popup notifications after export",
        default=True,
    )

    def draw(self, context):
        layout = self.layout
        layout.prop(self, "default_export_path")
        layout.prop(self, "default_format")
        layout.prop(self, "show_notifications")


def get_preferences():
    return bpy.context.preferences.addons[__package__].preferences


def register():
    bpy.utils.register_class(UnityExportPreferences)


def unregister():
    bpy.utils.unregister_class(UnityExportPreferences)
