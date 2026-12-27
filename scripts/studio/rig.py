"""Armatures, rigid skinning (mechanical parts) and keyframed animation clips."""
import math

import bpy
from mathutils import Vector, Euler

__all__ = ['armature', 'bind_rigid', 'bind_auto', 'animate']


def armature(name, bones):
    """bones = {name: (head, tail, parent_name_or_None)}; list parents first."""
    arm = bpy.data.armatures.new(name)
    o = bpy.data.objects.new(name, arm)
    bpy.context.scene.collection.objects.link(o)
    bpy.context.view_layer.objects.active = o
    bpy.ops.object.mode_set(mode='EDIT')
    for bone, (head, tail, par) in bones.items():
        eb = arm.edit_bones.new(bone)
        eb.head, eb.tail = Vector(head), Vector(tail)
        if par:
            eb.parent = arm.edit_bones[par]
    bpy.ops.object.mode_set(mode='OBJECT')
    return o


def bind_rigid(arm, obj, bone):
    """Weight every vertex of a part to one bone (robots, machines, doors, wheels)."""
    if obj.data.users > 1:
        obj.data = obj.data.copy()
    group = obj.vertex_groups.new(name=bone)
    group.add(range(len(obj.data.vertices)), 1.0, 'REPLACE')
    obj.modifiers.new('armature', 'ARMATURE').object = arm
    bpy.context.view_layer.update()
    obj.parent = arm
    obj.matrix_parent_inverse = arm.matrix_world.inverted()


def bind_auto(arm, mesh):
    """Automatic weights for one watertight organic mesh. Raises if any vertex is left unweighted."""
    bpy.ops.object.select_all(action='DESELECT')
    mesh.select_set(True)
    arm.select_set(True)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.parent_set(type='ARMATURE_AUTO')
    bad = sum(1 for v in mesh.data.vertices if not v.groups)
    if bad:
        raise RuntimeError(f'{bad} unweighted vertices: remesh to one watertight surface first')


def animate(arm, clip, keys, fps=24):
    """keys = {frame: {bone: (rx, ry, rz)}}; creates a named action.
    Angles are degrees about the MODEL's X, Y, Z axes (not the bone's local axes), so
    on a front-facing -Y model, negative Y raises the +X arm sideways."""
    scene = bpy.context.scene
    scene.render.fps = fps
    arm.animation_data_create()
    arm.animation_data.action = bpy.data.actions.new(clip)
    for frame, pose in sorted(keys.items()):
        for bone, rot in pose.items():
            pb = arm.pose.bones[bone]
            rest = pb.bone.matrix_local.to_quaternion()
            world = Euler([math.radians(a) for a in rot], 'XYZ').to_quaternion()
            pb.rotation_mode = 'QUATERNION'
            pb.rotation_quaternion = rest.inverted() @ world @ rest
            pb.keyframe_insert('rotation_quaternion', frame=frame)
    scene.frame_start, scene.frame_end = min(keys), max(keys)
    scene.frame_set(scene.frame_start)
