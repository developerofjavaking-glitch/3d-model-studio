"""Usage: -- model.blend outdir glb,gltf,fbx,obj,stl,ply,usdz,blend [--stl-scale 1000]"""
import argparse
import json
import os
import shutil
import sys

import bpy

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from studio.core import argv, open_blend  # noqa: E402

FORMATS = ('glb', 'gltf', 'fbx', 'obj', 'stl', 'ply', 'usdz', 'blend')
ap = argparse.ArgumentParser()
ap.add_argument('blend')
ap.add_argument('out')
ap.add_argument('formats')
ap.add_argument('--stl-scale', type=float, default=1000.0, help='metres to millimetres')
a = ap.parse_args(argv())
wanted = [f.strip().lower().lstrip('.') for f in a.formats.split(',') if f.strip()]
if 'all' in wanted:
    wanted = list(FORMATS)
unknown = [f for f in wanted if f not in FORMATS]
if unknown or not wanted:
    sys.exit(f'unsupported format(s) {unknown}; choose from {", ".join(FORMATS)}')
open_blend(a.blend)
out = os.path.abspath(a.out)
os.makedirs(out, exist_ok=True)
p = lambda *n: os.path.join(out, *n)

meshes = [o for o in bpy.context.scene.objects if o.type == 'MESH']


def apply_modifiers():
    """Bake bevels etc. into the mesh so every format gets the same geometry.
    Armature modifiers stay; linked duplicates keep sharing one mesh."""
    groups = {}
    for o in meshes:
        groups.setdefault(o.data, []).append(o)
    for data, users in groups.items():
        first = users[0]
        mods = [m for m in first.modifiers if m.type != 'ARMATURE']
        if not mods or data.shape_keys:
            continue
        arms = [m for m in first.modifiers if m.type == 'ARMATURE']
        for m in arms:
            m.show_viewport = False
        dg = bpy.context.evaluated_depsgraph_get()
        new = bpy.data.meshes.new_from_object(first.evaluated_get(dg), preserve_all_data_layers=True,
                                              depsgraph=dg)
        for m in arms:
            m.show_viewport = True
        for o in users:
            o.data = new
            for m in [m for m in o.modifiers if m.type != 'ARMATURE']:
                o.modifiers.remove(m)


apply_modifiers()
shapes = any(o.data.shape_keys for o in meshes)
animated = bool(bpy.data.actions)


def gltf(path, kind):
    # export_apply would discard shape keys, so turn it off when they exist
    bpy.ops.export_scene.gltf(filepath=path, export_format=kind, export_apply=not shapes,
                              export_animations=animated)


def gltf_separate():
    os.makedirs(p('gltf'), exist_ok=True)
    gltf(p('gltf', 'model.gltf'), 'GLTF_SEPARATE')


jobs = {
    'glb': lambda: gltf(p('model.glb'), 'GLB'),
    'gltf': gltf_separate,
    'fbx': lambda: bpy.ops.export_scene.fbx(
        filepath=p('model.fbx'), path_mode='COPY', embed_textures=True,
        use_mesh_modifiers=not shapes, add_leaf_bones=False, bake_anim=animated,
        apply_scale_options='FBX_SCALE_UNITS', object_types={'ARMATURE', 'MESH', 'EMPTY'}),
    'obj': lambda: bpy.ops.wm.obj_export(filepath=p('model.obj'), path_mode='COPY',
                                         export_pbr_extensions=True),
    'stl': lambda: bpy.ops.wm.stl_export(filepath=p('model.stl'), global_scale=a.stl_scale),
    'ply': lambda: bpy.ops.wm.ply_export(filepath=p('model.ply')),
    'usdz': lambda: bpy.ops.wm.usd_export(filepath=p('model.usdz'), export_animation=animated),
    'blend': lambda: bpy.ops.wm.save_as_mainfile(filepath=p('model.blend'), copy=True),
}
for f in wanted:
    jobs[f]()
    print('exported', f)
with open(p('manifest.json'), 'w', encoding='utf-8') as fh:
    json.dump({'formats': wanted, 'animated': animated,
               'files': sorted(os.path.relpath(os.path.join(r, n), out)
                               for r, _, ns in os.walk(out) for n in ns)}, fh, indent=2)
shutil.make_archive(out.rstrip('/\\') + '_package', 'zip', out)
