bl_info = {
    "name": "Blender to Unity Exporter",
    "author": "David Spielberg",
    "version": (2, 0, 0),
    "blender": (3, 0, 0),
    "location": "3D View > Side Panel (N) > Unity Export",
    "description": "Export selected models in FBX/OBJ format optimized for Unity",
    "category": "Import-Export",
    "doc_url": "https://github.com/Spielberg73/blender-export-unity-addon",
}

import bpy
from . import operators
from . import panels
from . import preferences
from . import properties


modules = (
    properties,
    preferences,
    operators,
    panels,
)


def register():
    for mod in modules:
        mod.register()


def unregister():
    for mod in reversed(modules):
        mod.unregister()


if __name__ == "__main__":
    register()
