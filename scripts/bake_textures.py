"""Bake procedural materials to image textures. Constant materials (metal, glass, lamps)
are left alone because exporters already handle them. Usage: -- in.blend out.blend [size]"""
import os
import sys

import bpy

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from studio.core import argv, open_blend, save  # noqa: E402

args = argv()
open_blend(args[0])
res = int(args[2]) if len(args) > 2 else 1024
sc = bpy.context.scene
sc.render.engine = 'CYCLES'
sc.cycles.samples = 8
SOCKETS = {'Base Color': 'color', 'Roughness': 'rough', 'Metallic': 'metal',
           'Normal': 'normal', 'Emission Color': 'emit'}


def principled(m):
    return next((n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None)


def procedural(m):
    if not (m and m.use_nodes and principled(m)):
        return False
    b = principled(m)
    for s in SOCKETS:
        if b.inputs[s].is_linked:
            src = b.inputs[s].links[0].from_node
            if src.type not in {'TEX_IMAGE', 'NORMAL_MAP'}:
                return True
    return False


done = set()
for o in [o for o in sc.objects if o.type == 'MESH']:
    if o.data in done or not any(procedural(s.material) for s in o.material_slots):
        continue
    bpy.ops.object.select_all(action='DESELECT')
    o.select_set(True)
    bpy.context.view_layer.objects.active = o
    if o.data.users == 1 and o.data.shape_keys is None:
        for m in [m for m in o.modifiers if m.type != 'ARMATURE']:
            bpy.ops.object.modifier_apply(modifier=m.name)
    done.add(o.data)
    bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.smart_project(island_margin=0.02)
    bpy.ops.object.mode_set(mode='OBJECT')

    targets = []                                    # slot indices that will use the bake
    originals = {}
    for i, slot in enumerate(o.material_slots):
        if slot.material:
            originals[i] = slot.material
            if procedural(slot.material):
                targets.append(i)
            o.data.materials[i] = slot.material.copy()
    mats = [s.material for s in o.material_slots if s.material]
    # Only sockets that are driven by nodes need a map; constants export as they are.
    wanted = {m: [s for s in SOCKETS if principled(m) and principled(m).inputs[s].is_linked]
              for i, m in ((i, o.material_slots[i].material) for i in targets)}
    images = {}
    for sock, key in SOCKETS.items():
        if not any(sock in socks for socks in wanted.values()):
            continue
        img = bpy.data.images.new(f'{o.name}_{key}', res, res)
        if key not in ('color', 'emit'):
            img.colorspace_settings.name = 'Non-Color'
        restore, texs = [], []
        for m in mats:
            m.use_nodes = True
            n, l = m.node_tree.nodes, m.node_tree.links
            tex = n.new('ShaderNodeTexImage')
            tex.image, n.active = img, tex
            texs.append((n, tex))
            if key == 'normal' or not principled(m):
                continue
            src = principled(m).inputs[sock]
            output = next(x for x in n if x.type == 'OUTPUT_MATERIAL' and x.is_active_output)
            emit = n.new('ShaderNodeEmission')
            if src.is_linked:
                l.new(src.links[0].from_socket, emit.inputs['Color'])
            else:
                v = src.default_value
                emit.inputs['Color'].default_value = (
                    tuple(v) if sock in ('Base Color', 'Emission Color') else (v, v, v, 1))
            old = output.inputs['Surface'].links[0].from_socket
            l.new(emit.outputs[0], output.inputs['Surface'])
            restore.append((m, old, output, emit))
        bpy.ops.object.bake(type='NORMAL' if key == 'normal' else 'EMIT', margin=8)
        for m, old, output, emit in restore:
            m.node_tree.links.new(old, output.inputs['Surface'])
            m.node_tree.nodes.remove(emit)
        for n, tex in texs:
            n.remove(tex)
        img.pack()
        images[sock] = img

    # Plug maps into the copied material, so coat, glass, IOR, sheen and emission strength survive.
    for m, socks in wanted.items():
        n, l = m.node_tree.nodes, m.node_tree.links
        b = principled(m)
        for sock in socks:
            t = n.new('ShaderNodeTexImage')
            t.image = images[sock]
            if sock == 'Normal':
                nm = n.new('ShaderNodeNormalMap')
                l.new(t.outputs['Color'], nm.inputs['Color'])
                l.new(nm.outputs[0], b.inputs[sock])
            else:
                l.new(t.outputs['Color'], b.inputs[sock])
    for i, original in originals.items():          # constant materials stay shared
        if i not in targets:
            o.data.materials[i] = original
    print('baked', o.name)
save(args[1])
