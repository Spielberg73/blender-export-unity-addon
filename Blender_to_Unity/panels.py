import bpy


class UNITY_PT_export_main(bpy.types.Panel):
    """Main export panel"""
    bl_label = "Unity Export"
    bl_idname = "UNITY_PT_export_main"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Unity Export"

    def draw(self, context):
        layout = self.layout
        settings = context.scene.unity_export

        # Format and filename
        layout.prop(settings, "export_format")
        layout.prop(settings, "custom_filename", icon='FILE')

        # Export button
        selected_count = len(context.selected_objects)
        if selected_count > 0:
            layout.operator("unity_export.export", text=f"Export ({selected_count} selected)", icon='EXPORT')
        else:
            row = layout.row()
            row.enabled = False
            row.operator("unity_export.export", text="Export (select objects)", icon='EXPORT')


class UNITY_PT_export_path(bpy.types.Panel):
    """Export path sub-panel"""
    bl_label = "Export Path"
    bl_idname = "UNITY_PT_export_path"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Unity Export"
    bl_parent_id = "UNITY_PT_export_main"
    bl_options = {'DEFAULT_CLOSED'}

    def draw(self, context):
        layout = self.layout
        settings = context.scene.unity_export

        layout.prop(settings, "use_custom_path")
        if settings.use_custom_path:
            row = layout.row(align=True)
            row.prop(settings, "custom_path", text="")
            row.operator("unity_export.browse_path", text="", icon='FILE_FOLDER')


class UNITY_PT_export_options(bpy.types.Panel):
    """Export options sub-panel"""
    bl_label = "Options"
    bl_idname = "UNITY_PT_export_options"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Unity Export"
    bl_parent_id = "UNITY_PT_export_main"
    bl_options = {'DEFAULT_CLOSED'}

    def draw(self, context):
        layout = self.layout
        settings = context.scene.unity_export

        layout.prop(settings, "global_scale")
        layout.prop(settings, "apply_modifiers")
        layout.prop(settings, "apply_transform")
        layout.prop(settings, "export_materials")
        layout.prop(settings, "mesh_only")

        layout.separator()
        layout.label(text="FBX Options:")
        col = layout.column()
        col.enabled = settings.export_format == 'FBX'
        col.prop(settings, "export_animations")
        col.prop(settings, "export_armatures")
        col.prop(settings, "smoothing")


class UNITY_PT_export_batch(bpy.types.Panel):
    """Batch export sub-panel"""
    bl_label = "Batch Export"
    bl_idname = "UNITY_PT_export_batch"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Unity Export"
    bl_parent_id = "UNITY_PT_export_main"
    bl_options = {'DEFAULT_CLOSED'}

    def draw(self, context):
        layout = self.layout
        settings = context.scene.unity_export

        layout.prop(settings, "batch_mode")

        if settings.batch_mode == 'INDIVIDUAL':
            layout.label(text="Each object exports as its own file.", icon='INFO')
        elif settings.batch_mode == 'COLLECTION':
            layout.label(text="Each collection exports as one file.", icon='INFO')


classes = (
    UNITY_PT_export_main,
    UNITY_PT_export_path,
    UNITY_PT_export_options,
    UNITY_PT_export_batch,
)


def register():
    for cls in classes:
        bpy.utils.register_class(cls)


def unregister():
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)
