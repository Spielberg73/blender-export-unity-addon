import os

import bpy

from .preferences import get_preferences


MESH_TYPES = {'MESH'}
EXPORTABLE_TYPES = {'MESH', 'ARMATURE', 'EMPTY', 'CURVE', 'SURFACE'}


def _get_export_dir(settings):
    """Determine the export directory based on settings and preferences."""
    if settings.use_custom_path and settings.custom_path:
        return bpy.path.abspath(settings.custom_path)

    prefs = get_preferences()
    if prefs.default_export_path:
        return bpy.path.abspath(prefs.default_export_path)

    blend_path = bpy.path.abspath("//")
    if blend_path:
        return blend_path

    return ""


def _get_filename(settings, obj=None):
    """Build the filename for export."""
    if settings.custom_filename:
        name = settings.custom_filename
    elif obj:
        name = obj.name
    else:
        name = "export"

    # Sanitize filename
    name = bpy.path.clean_name(name)
    ext = settings.export_format.lower()
    return f"{name}.{ext}"


def _filter_objects(objects, mesh_only):
    """Filter objects to only include exportable types."""
    allowed = MESH_TYPES if mesh_only else EXPORTABLE_TYPES
    return [obj for obj in objects if obj.type in allowed]


def _get_armature_for_mesh(obj):
    """Return the armature modifier target for a mesh, if any."""
    if obj.type != 'MESH':
        return None
    for mod in obj.modifiers:
        if mod.type == 'ARMATURE' and mod.object:
            return mod.object
    return None


def _export_fbx(filepath, settings, use_selection=True):
    """Run the FBX export with Unity-optimized settings."""
    kwargs = {
        "filepath": filepath,
        "use_selection": use_selection,
        "apply_unit_scale": True,
        "global_scale": settings.global_scale,
        "axis_forward": '-Z',
        "axis_up": 'Y',
        "bake_anim": settings.export_animations,
        "use_mesh_modifiers": settings.apply_modifiers,
        "mesh_smooth_type": settings.smoothing,
        "add_leaf_bones": False,
        "use_armature_deform_only": True,
        "path_mode": 'AUTO',
    }

    if settings.apply_transform:
        kwargs["bake_space_transform"] = True

    if not settings.export_armatures:
        kwargs["object_types"] = {'MESH', 'EMPTY'}
    else:
        kwargs["object_types"] = {'MESH', 'ARMATURE', 'EMPTY'}

    bpy.ops.export_scene.fbx(**kwargs)


def _export_obj(filepath, settings, use_selection=True):
    """Run the OBJ export with Unity-optimized settings."""
    bpy.ops.export_scene.obj(
        filepath=filepath,
        use_selection=use_selection,
        axis_forward='-Z',
        axis_up='Y',
        use_materials=settings.export_materials,
        use_mesh_modifiers=settings.apply_modifiers,
        global_scale=settings.global_scale,
    )


def _do_export(filepath, settings, use_selection=True):
    """Dispatch to the correct exporter."""
    if settings.export_format == 'FBX':
        _export_fbx(filepath, settings, use_selection)
    else:
        _export_obj(filepath, settings, use_selection)


class UNITY_OT_export(bpy.types.Operator):
    """Export selected objects optimized for Unity"""
    bl_idname = "unity_export.export"
    bl_label = "Export to Unity"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        settings = context.scene.unity_export

        # Validate blend file is saved (needed for relative paths)
        export_dir = _get_export_dir(settings)
        if not export_dir:
            self.report({'ERROR'}, "Please save the .blend file first, or set a custom export path.")
            return {'CANCELLED'}

        if not os.path.isdir(export_dir):
            try:
                os.makedirs(export_dir, exist_ok=True)
            except OSError as e:
                self.report({'ERROR'}, f"Cannot create export directory: {e}")
                return {'CANCELLED'}

        selected = context.selected_objects
        if not selected:
            self.report({'WARNING'}, "No objects selected.")
            return {'CANCELLED'}

        # Filter to exportable objects
        objects = _filter_objects(selected, settings.mesh_only)

        # Include armatures linked to selected meshes
        if settings.mesh_only and settings.export_armatures:
            armatures = set()
            for obj in objects:
                arm = _get_armature_for_mesh(obj)
                if arm:
                    armatures.add(arm)
            objects = list(set(objects) | armatures)

        if not objects:
            self.report({'WARNING'}, "No exportable mesh objects in selection.")
            return {'CANCELLED'}

        # --- Single file export ---
        if settings.batch_mode == 'SINGLE':
            filepath = os.path.join(export_dir, _get_filename(settings))
            # Select only the filtered objects
            bpy.ops.object.select_all(action='DESELECT')
            for obj in objects:
                obj.select_set(True)
            _do_export(filepath, settings, use_selection=True)
            # Restore original selection
            bpy.ops.object.select_all(action='DESELECT')
            for obj in selected:
                obj.select_set(True)
            self.report({'INFO'}, f"Exported to {filepath}")
            return {'FINISHED'}

        # --- Individual file export ---
        if settings.batch_mode == 'INDIVIDUAL':
            exported = 0
            bpy.ops.object.select_all(action='DESELECT')
            mesh_objects = [o for o in objects if o.type == 'MESH']
            for obj in mesh_objects:
                obj.select_set(True)
                arm = _get_armature_for_mesh(obj)
                if arm and settings.export_armatures:
                    arm.select_set(True)
                filepath = os.path.join(export_dir, _get_filename(settings, obj))
                _do_export(filepath, settings, use_selection=True)
                obj.select_set(False)
                if arm:
                    arm.select_set(False)
                exported += 1
            # Restore original selection
            bpy.ops.object.select_all(action='DESELECT')
            for obj in selected:
                obj.select_set(True)
            self.report({'INFO'}, f"Exported {exported} file(s) to {export_dir}")
            return {'FINISHED'}

        # --- Collection export ---
        if settings.batch_mode == 'COLLECTION':
            collections_done = set()
            exported = 0
            for obj in objects:
                for col in obj.users_collection:
                    if col.name in collections_done:
                        continue
                    collections_done.add(col.name)
                    col_objects = _filter_objects(list(col.objects), settings.mesh_only)
                    if not col_objects:
                        continue
                    bpy.ops.object.select_all(action='DESELECT')
                    for co in col_objects:
                        co.select_set(True)
                        if settings.export_armatures:
                            arm = _get_armature_for_mesh(co)
                            if arm:
                                arm.select_set(True)
                    name = bpy.path.clean_name(col.name)
                    ext = settings.export_format.lower()
                    filepath = os.path.join(export_dir, f"{name}.{ext}")
                    _do_export(filepath, settings, use_selection=True)
                    exported += 1
            # Restore original selection
            bpy.ops.object.select_all(action='DESELECT')
            for obj in selected:
                obj.select_set(True)
            self.report({'INFO'}, f"Exported {exported} collection(s) to {export_dir}")
            return {'FINISHED'}

        return {'CANCELLED'}


class UNITY_OT_browse_export_path(bpy.types.Operator):
    """Browse for export directory"""
    bl_idname = "unity_export.browse_path"
    bl_label = "Browse Export Path"

    directory: bpy.props.StringProperty(subtype='DIR_PATH')

    def execute(self, context):
        context.scene.unity_export.custom_path = self.directory
        context.scene.unity_export.use_custom_path = True
        return {'FINISHED'}

    def invoke(self, context, event):
        context.window_manager.fileselect_add(self)
        return {'RUNNING_MODAL'}


classes = (
    UNITY_OT_export,
    UNITY_OT_browse_export_path,
)


def register():
    for cls in classes:
        bpy.utils.register_class(cls)


def unregister():
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)
