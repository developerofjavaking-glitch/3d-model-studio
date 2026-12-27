"""Quality gate. Usage: -- model.blend [--budget N] [--json report.json]. Exit 1 on errors."""
import argparse
import json
import os
import sys

import bpy
import bmesh
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from studio.core import argv, open_blend, bounds  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument('blend')
ap.add_argument('--budget', type=int, default=0)
ap.add_argument('--json')
a = ap.parse_args(argv())
open_blend(a.blend)

errors, warnings, parts, boxes = [], [], [], {}
dg = bpy.context.evaluated_depsgraph_get()
for o in bpy.context.scene.objects:
    if o.type != 'MESH' or o.hide_render:
        continue
    ev = o.evaluated_get(dg)
    me = ev.to_mesh()
    me.calc_loop_triangles()
    tris = len(me.loop_triangles)
    bm = bmesh.new()
    bm.from_mesh(me)
    open_edges = sum(not e.is_manifold for e in bm.edges)
    loose = sum(not v.link_faces for v in bm.verts)
    zero = sum(f.calc_area() < 1e-10 for f in bm.faces)
    if not tris:
        errors.append(f'{o.name}: empty mesh')
    if open_edges and not o.get('open_ok'):
        warnings.append(f'{o.name}: {open_edges} non-manifold edges')
    elif not open_edges and bm.calc_volume(signed=True) < 0:
        errors.append(f'{o.name}: normals point inward')
    if loose:
        errors.append(f'{o.name}: {loose} loose vertices')
    if zero:
        warnings.append(f'{o.name}: {zero} zero-area faces')
    if not o.data.materials:
        errors.append(f'{o.name}: no material')
    if any(abs(s - 1) > 1e-4 for s in o.scale) and o.data.users == 1:
        warnings.append(f'{o.name}: scale not applied')
    pts = [o.matrix_world @ Vector(c) for c in o.bound_box]
    boxes[o.name] = ([min(p[i] for p in pts) for i in range(3)],
                     [max(p[i] for p in pts) for i in range(3)])
    parts.append({'name': o.name, 'triangles': tris})
    bm.free()
    ev.to_mesh_clear()

used = {s.material for o in bpy.context.scene.objects if o.type == 'MESH'
        for s in o.material_slots if s.material}
rough = set()
for m in used:
    b = next((n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None) if m.use_nodes else None
    if not b:
        continue
    c, r = b.inputs['Base Color'], b.inputs['Roughness']
    if not c.is_linked and all(abs(v - 0.8) < 0.01 for v in c.default_value[:3]):
        warnings.append(f'material {m.name}: still default grey')
    rough.add('map' if r.is_linked else round(r.default_value, 2))
if len(used) > 2 and len(rough) == 1 and 'map' not in rough:
    warnings.append('every material has the same roughness: surfaces will look like plastic')

lo, hi = bounds()
size = [round(v, 4) for v in hi - lo]
gap = max(size) * 0.005
for n, (al, ah) in boxes.items():
    if len(boxes) > 1 and not any(
            all(al[i] <= bh[i] + gap and bl[i] <= ah[i] + gap for i in range(3))
            for m, (bl, bh) in boxes.items() if m != n):
        warnings.append(f'{n}: floating, touches no other part')
low = [n for n, (bl, _) in boxes.items()
       if bl[2] < -max(size) * 0.01 and not bpy.context.scene.objects[n].get('below_ok')]
if low:
    warnings.append(f'parts go below ground: {low[:5]}')
total = sum(p['triangles'] for p in parts)
if a.budget and total > a.budget:
    errors.append(f'triangles {total} exceed budget {a.budget}')

report = {'triangles': total, 'objects': len(parts), 'size_m': size,
          'errors': errors, 'warnings': warnings, 'parts': parts}
if a.json:
    with open(a.json, 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=2)
print('TRIANGLES', total, '| OBJECTS', len(parts), '| SIZE (m)', size)
for line in errors:
    print('ERROR', line)
for line in warnings:
    print('WARN ', line)
if not errors and not warnings:
    print('NO PROBLEMS FOUND')
sys.exit(1 if errors else 0)
