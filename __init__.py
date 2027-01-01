# SPDX-License-Identifier: GPL-3.0-or-later

bl_info = {
    "name": "Fast Set Origin",
    "author": "Stanislav Kolesnikov",
    "version": (1, 0, 5),
    "blender": (3, 4, 1),
    "location": "View 3D > Sidebar > FastTools",
    "description": "Set origin of the selected object to selected vertexes",
    "warning": "",
    "wiki_url": "",
    "tracker_url": "",
    "category": "Object"
}


import bpy
import bmesh
from mathutils import Vector
from bpy.types import Panel, Operator

def my_button_function(self, context):

    obj = context.edit_object
    if obj is None or obj.type != 'MESH':
        self.report({'WARNING'}, "Edit a mesh first")
        return {'CANCELLED'}

    bm = bmesh.from_edit_mesh(obj.data)
    selected_verts = [v for v in bm.verts if v.select]
    if not selected_verts:
        self.report({'WARNING'}, "Select at least one vertex")
        return {'CANCELLED'}

    center = sum((v.co for v in selected_verts), Vector()) / len(selected_verts)
    world_center = obj.matrix_world @ center
    bpy.ops.object.mode_set(mode='OBJECT')
    try:
        context.scene.cursor.location = world_center
        return bpy.ops.object.origin_set(type='ORIGIN_CURSOR', center='MEDIAN')
    finally:
        bpy.ops.object.mode_set(mode='EDIT')

class MyPanel(Panel):
    bl_label = "Set Origin To Vertexes"
    bl_idname = "OBJECT_PT_set_origin_panel"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "FastTools"
    bl_context = "mesh_edit"

    def draw(self, context):
        layout = self.layout
        layout.operator("object.set_origin_button", text="Set Origin To Vertexes")

class MyButton(Operator):
    bl_idname = "object.set_origin_button"
    bl_label = "Set Origin To Vertexes"

    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        return my_button_function(self, context)
    
classes = [
    MyPanel,
    MyButton
]

def register():
    for cl in classes:
        bpy.utils.register_class(cl)

def unregister():
    for cl in reversed(classes):
        bpy.utils.unregister_class(cl)

if __name__ == "__main__":
    register()
