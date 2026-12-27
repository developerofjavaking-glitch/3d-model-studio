"""Scene setup, argument parsing, object creation and finishing."""
import os
import sys
import math

import bpy
import bmesh
from mathutils import Vector

__all__ = ['argv', 'reset', 'open_blend', 'save', 'collection', 'new_object', 'from_bmesh',
           'from_pydata', 'finish', 'smooth', 'bevel', 'mirror', 'instance', 'radial_array',
           'linear_array', 'parent', 'join', 'boolean', 'bounds']


def argv():
    """Script arguments under both `blender -b --python x.py -- a b` and `python x.py a b`."""
    a = sys.argv
    if '--' in a:
        return a[a.index('--') + 1:]
    return [] if os.path.basename(a[0]).lower().startswith('blender') else a[1:]


def reset():
    """Empty metric scene. Convention: metres, Z up, the model's front faces -Y."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    units = bpy.context.scene.unit_settings
    units.system, units.scale_length = 'METRIC', 1.0


def open_blend(path):
    bpy.ops.wm.open_mainfile(filepath=os.path.abspath(path))


def save(path='model.blend'):
    path = os.path.abspath(path)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=path)
    print('saved', path)
    return path


def collection(name):
    col = bpy.data.collections.get(name)
    if col is None:
        col = bpy.data.collections.new(name)
        bpy.context.scene.collection.children.link(col)
    return col


def new_object(name, data, loc=(0, 0, 0), rot=(0, 0, 0), col=None):
    o = bpy.data.objects.new(name, data)
    o.location = loc
    o.rotation_euler = [math.radians(a) for a in rot]
    (collection(col) if col else bpy.context.scene.collection).objects.link(o)
    return o


def from_bmesh(name, bm, mat=None, loc=(0, 0, 0), rot=(0, 0, 0), col=None):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    if mat:
        me.materials.append(mat)
    return new_object(name, me, loc, rot, col)


def from_pydata(name, verts, faces, mat=None, **kw):
    bm = bmesh.new()
    vs = [bm.verts.new(v) for v in verts]
    for f in faces:
        bm.faces.new([vs[i] for i in f])
    return from_bmesh(name, bm, mat, **kw)


def smooth(o, angle=35):
    """Smooth shading that keeps edges sharper than `angle` degrees."""
    for p in o.data.polygons:
        p.use_smooth = True
    o.data.set_sharp_from_angle(angle=math.radians(angle))
    return o


def bevel(o, width=0.005, segments=2, angle=30):
    m = o.modifiers.new('bevel', 'BEVEL')
    m.width, m.segments = width, segments
    m.limit_method, m.angle_limit = 'ANGLE', math.radians(angle)
    m.harden_normals = False
    return o


def finish(o, width=0.005, segments=2, angle=35):
    """Standard hard-surface finish: bevel, smooth shading, weighted normals."""
    if width:
        bevel(o, width, segments)
    smooth(o, angle)
    w = o.modifiers.new('weighted', 'WEIGHTED_NORMAL')
    w.keep_sharp = True
    return o


def mirror(o, name=None, axis='X'):
    """Real mirrored copy across the world plane, with correct normals."""
    i = 'XYZ'.index(axis)
    c = o.copy()
    c.data = o.data.copy()
    c.name = name or f'{o.name}_{axis}mirror'
    o.users_collection[0].objects.link(c)
    bpy.context.view_layer.update()
    s = [1, 1, 1]
    s[i] = -1
    from mathutils import Matrix
    mat = Matrix.Diagonal((*s, 1)) @ o.matrix_world
    c.data.transform(mat)
    c.data.flip_normals()
    c.parent = None
    c.matrix_world = Matrix.Identity(4)
    return c


def instance(o, loc, rot=(0, 0, 0), scale=1.0, name=None):
    """Linked duplicate: shares mesh data, so repeated parts stay cheap."""
    c = o.copy()
    c.name = name or o.name
    c.location = loc
    c.rotation_euler = [math.radians(a) for a in rot]
    c.scale = (scale,) * 3
    o.users_collection[0].objects.link(c)
    return c


def radial_array(o, count, radius, center=(0, 0, 0)):
    """Place `count` instances on a circle in the XY plane (o is the first)."""
    out = []
    for k in range(count):
        a = math.tau * k / count
        loc = (center[0] + math.cos(a) * radius, center[1] + math.sin(a) * radius, center[2])
        if k == 0:
            o.location, o.rotation_euler.z = loc, a
            out.append(o)
        else:
            out.append(instance(o, loc, (0, 0, math.degrees(a)), name=f'{o.name}_{k}'))
    return out


def linear_array(o, count, step):
    base = Vector(o.location)
    return [o] + [instance(o, base + Vector(step) * k, name=f'{o.name}_{k}')
                  for k in range(1, count)]


def parent(child, par):
    """Parent while keeping the child's world transform."""
    bpy.context.view_layer.update()
    child.parent = par
    child.matrix_parent_inverse = par.matrix_world.inverted()
    return child


def _select(objs, active):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = active


def join(objs, name):
    _select(objs, objs[0])
    bpy.ops.object.join()
    objs[0].name = name
    return objs[0]


def boolean(target, cutter, op='DIFFERENCE'):
    """Apply a boolean and remove the cutter."""
    m = target.modifiers.new('bool', 'BOOLEAN')
    m.operation, m.object, m.solver = op, cutter, 'EXACT'
    m.material_mode = 'TRANSFER'          # cut faces take the cutter's material
    _select([target], target)
    bpy.ops.object.modifier_apply(modifier=m.name)
    bpy.data.objects.remove(cutter, do_unlink=True)
    return target


def bounds(objs=None):
    bpy.context.view_layer.update()
    objs = objs or [o for o in bpy.context.scene.objects if o.type == 'MESH' and not o.hide_render]
    pts = [o.matrix_world @ Vector(c) for o in objs for c in o.bound_box]
    if not pts:
        raise RuntimeError('scene has no visible mesh')
    lo = Vector([min(p[i] for p in pts) for i in range(3)])
    hi = Vector([max(p[i] for p in pts) for i in range(3)])
    return lo, hi
