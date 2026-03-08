import bpy


class UnityExportSettings(bpy.types.PropertyGroup):
    export_format: bpy.props.EnumProperty(
        name="Format",
        description="Export file format",
        items=[
            ('FBX', "FBX", "Export as FBX (recommended for Unity)"),
            ('OBJ', "OBJ", "Export as OBJ"),
        ],
        default='FBX',
    )

    custom_filename: bpy.props.StringProperty(
        name="Filename",
        description="Custom filename for the exported file (without extension)",
        default="",
    )

    use_custom_path: bpy.props.BoolProperty(
        name="Custom Path",
        description="Use a custom export directory instead of the blend file location",
        default=False,
    )

    custom_path: bpy.props.StringProperty(
        name="Export Path",
        description="Directory where exported files will be saved",
        default="",
        subtype='DIR_PATH',
    )

    # FBX-specific options
    apply_modifiers: bpy.props.BoolProperty(
        name="Apply Modifiers",
        description="Apply modifiers before exporting",
        default=True,
    )

    export_animations: bpy.props.BoolProperty(
        name="Animations",
        description="Export animations (actions and NLA strips)",
        default=False,
    )

    export_armatures: bpy.props.BoolProperty(
        name="Armatures",
        description="Export armatures along with meshes",
        default=True,
    )

    apply_transform: bpy.props.BoolProperty(
        name="Apply Transform",
        description="Apply object transforms before exporting",
        default=True,
    )

    export_materials: bpy.props.BoolProperty(
        name="Materials",
        description="Export materials",
        default=True,
    )

    smoothing: bpy.props.EnumProperty(
        name="Smoothing",
        description="Smoothing type for exported mesh",
        items=[
            ('OFF', "None", "No smoothing"),
            ('FACE', "Face", "Face-based smoothing"),
            ('EDGE', "Edge", "Edge-based smoothing"),
        ],
        default='FACE',
    )

    # Batch export
    batch_mode: bpy.props.EnumProperty(
        name="Batch Mode",
        description="How to export multiple objects",
        items=[
            ('SINGLE', "Single File", "Export all selected objects into one file"),
            ('INDIVIDUAL', "Individual Files", "Export each selected object as a separate file"),
            ('COLLECTION', "By Collection", "Export each collection as a separate file"),
        ],
        default='SINGLE',
    )

    mesh_only: bpy.props.BoolProperty(
        name="Mesh Only",
        description="Only export mesh objects (skip cameras, lights, empties, etc.)",
        default=True,
    )

    global_scale: bpy.props.FloatProperty(
        name="Scale",
        description="Global scale factor for export",
        default=1.0,
        min=0.001,
        max=1000.0,
    )


def register():
    bpy.utils.register_class(UnityExportSettings)
    bpy.types.Scene.unity_export = bpy.props.PointerProperty(type=UnityExportSettings)


def unregister():
    del bpy.types.Scene.unity_export
    bpy.utils.unregister_class(UnityExportSettings)
