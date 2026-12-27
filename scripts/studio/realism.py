"""Realism helpers: aged surfaces, organic bodies, and detailed environment parts."""
import math
import random

import bpy

from .core import from_pydata, join, smooth, instance
from .geometry import cylinder, prism, rock, tube
from .materials import material, hex_color

__all__ = ['weathered', 'terrain_mat', 'fur_pattern', 'organic', 'corrugated', 'wire',
           'grass', 'tree', 'bolt_ring']


def _rgba(c):
    return (*(hex_color(c) if isinstance(c, str) else c), 1.0)


def _mix(nodes, links, fac, a, b):
    """RGBA mix. fac/a/b may be a socket or a value."""
    m = nodes.new('ShaderNodeMix')
    m.data_type = 'RGBA'
    for i, v in ((0, fac), (6, a), (7, b)):
        if isinstance(v, bpy.types.NodeSocket):
            links.new(v, m.inputs[i])
        else:
            m.inputs[i].default_value = v
    return m.outputs[2]


def _remap(nodes, links, src, lo, hi, out_lo, out_hi):
    r = nodes.new('ShaderNodeMapRange')
    for key, v in (('From Min', lo), ('From Max', hi), ('To Min', out_lo), ('To Max', out_hi)):
        r.inputs[key].default_value = v
    links.new(src, r.inputs['Value'])
    return r.outputs['Result']


def _noise(nodes, links, vector, scale):
    t = nodes.new('ShaderNodeTexNoise')
    t.inputs['Scale'].default_value = scale
    t.inputs['Detail'].default_value = 8
    links.new(vector, t.inputs['Vector'])
    return t.outputs['Fac']


def weathered(name, color, rough=0.5, metal=0.0, variation=0.12, rough_var=0.12, dirt=0.35,
              dirt_color='#3B2F22', wear=0.0, wear_color='#B9BDC2', scale=6.0, bump=0.08, coat=0.0):
    """Aged PBR surface: colour and roughness break-up, grime in crevices, optional paint
    chips on edges (`wear` 0..1) and fine bump. Bake before export."""
    m = material(name, color, rough, metal, coat=coat)
    n, l = m.node_tree.nodes, m.node_tree.links
    b = n['Principled BSDF']
    pos = n.new('ShaderNodeTexCoord').outputs['Object']
    big = _noise(n, l, pos, scale)
    fine = _noise(n, l, pos, scale * 9)
    base = hex_color(color) if isinstance(color, str) else color
    dark = (*(v * (1 - variation) for v in base), 1)
    light = (*(min(1.0, v * (1 + variation)) for v in base), 1)
    out = _mix(n, l, _remap(n, l, big, 0.35, 0.65, 0, 1), dark, light)
    if dirt:
        ao = n.new('ShaderNodeAmbientOcclusion')
        ao.inputs['Distance'].default_value = 0.12
        grime = _remap(n, l, ao.outputs['AO'], 0.35, 0.95, dirt, 0)
        out = _mix(n, l, grime, out, _rgba(dirt_color))
    if wear:
        bev = n.new('ShaderNodeBevel')                 # Cycles: rounded normal differs at edges
        bev.inputs['Radius'].default_value = 0.012
        dot = n.new('ShaderNodeVectorMath')
        dot.operation = 'DOT_PRODUCT'
        l.new(bev.outputs['Normal'], dot.inputs[0])
        l.new(n.new('ShaderNodeNewGeometry').outputs['Normal'], dot.inputs[1])
        edge = _remap(n, l, dot.outputs['Value'], 0.995, 0.93, 0, wear)
        chips = _remap(n, l, fine, 0.42, 0.58, 0, 1)
        mul = n.new('ShaderNodeMath')
        mul.operation = 'MULTIPLY'
        l.new(edge, mul.inputs[0])
        l.new(chips, mul.inputs[1])
        out = _mix(n, l, mul.outputs[0], out, _rgba(wear_color))
    l.new(out, b.inputs['Base Color'])
    if rough_var:
        l.new(_remap(n, l, big, 0.35, 0.65, max(0.02, rough - rough_var),
                     min(1.0, rough + rough_var)), b.inputs['Roughness'])
    if bump:
        bmp = n.new('ShaderNodeBump')
        bmp.inputs['Strength'].default_value = bump
        bmp.inputs['Distance'].default_value = 0.005
        l.new(fine, bmp.inputs['Height'])
        l.new(bmp.outputs['Normal'], b.inputs['Normal'])
    return m


def terrain_mat(name='ground', grass='#4E7A32', dirt='#755B3D', scale=0.6):
    """Grass on flat ground, soil on slopes and in random patches."""
    m = material(name, grass, 0.92)
    n, l = m.node_tree.nodes, m.node_tree.links
    b = n['Principled BSDF']
    pos = n.new('ShaderNodeTexCoord').outputs['Object']
    sep = n.new('ShaderNodeSeparateXYZ')
    l.new(n.new('ShaderNodeNewGeometry').outputs['Normal'], sep.inputs[0])
    patches = _mix(n, l, _remap(n, l, _noise(n, l, pos, scale), 0.48, 0.60, 0, 1),
                   _rgba(grass), _rgba(dirt))
    out = _mix(n, l, _remap(n, l, sep.outputs['Z'], 0.72, 0.94, 0, 1), _rgba(dirt), patches)
    l.new(out, b.inputs['Base Color'])
    return m


def fur_pattern(name, base='#D87A28', mark='#1E1B18', mode='stripes', scale=4.0, rough=0.8):
    """Tiger stripes (mode='stripes') or cheetah spots (mode='spots')."""
    m = material(name, base, rough)
    n, l = m.node_tree.nodes, m.node_tree.links
    pos = n.new('ShaderNodeTexCoord').outputs['Object']
    if mode == 'stripes':
        t = n.new('ShaderNodeTexWave')
        t.bands_direction = 'Y'
        t.inputs['Distortion'].default_value = 5.0
        src, lo, hi = t.outputs['Fac'], 0.30, 0.45
    else:
        t = n.new('ShaderNodeTexVoronoi')
        src, lo, hi = t.outputs['Distance'], 0.28, 0.36
    t.inputs['Scale'].default_value = scale
    l.new(pos, t.inputs['Vector'])
    out = _mix(n, l, _remap(n, l, src, lo, hi, 0, 1), _rgba(mark), _rgba(base))
    l.new(out, n['Principled BSDF'].inputs['Base Color'])
    return m


def _apply(o, mod):
    bpy.ops.object.select_all(action='DESELECT')
    o.select_set(True)
    bpy.context.view_layer.objects.active = o
    bpy.ops.object.modifier_apply(modifier=mod.name)


def organic(name, parts, mat, voxel=0.02, soften=6, max_tris=40000):
    """Fuse overlapping primitives (spheres, tubes, lofts) into ONE smooth watertight skin.
    Use for bodies of people, animals, birds and fish. Keep voxel under half the thinnest limb."""
    for p in parts:
        p.modifiers.clear()
    o = join(parts, name) if len(parts) > 1 else parts[0]
    o.name = name
    m = o.modifiers.new('remesh', 'REMESH')
    m.mode, m.voxel_size = 'VOXEL', voxel
    _apply(o, m)
    if soften:
        m = o.modifiers.new('soften', 'SMOOTH')
        m.factor, m.iterations = 0.6, soften
        _apply(o, m)
    o.data.calc_loop_triangles()
    tris = len(o.data.loop_triangles)
    if max_tris and tris > max_tris:
        m = o.modifiers.new('reduce', 'DECIMATE')
        m.ratio = max_tris / tris
        _apply(o, m)
    o.data.materials.clear()
    o.data.materials.append(mat)
    return smooth(o, 60)


def corrugated(name, width, length, mat, loc=(0, 0, 0), rot=(0, 0, 0), pitch=0.076,
               amp=0.012, thickness=0.004, **kw):
    """Real wavy tin sheet: waves across X, ridges running along local Y."""
    steps = max(8, int(width / pitch * 8))
    top = [(-width / 2 + width * i / steps,
            amp * math.sin(math.tau * width * i / steps / pitch)) for i in range(steps + 1)]
    low = [(x, z - thickness) for x, z in reversed(top)]
    return prism(name, top + low, length, loc, mat, axis='Y', bev=0, rot=rot, **kw)


def wire(name, start, end, mat, sag=0.3, radius=0.008, segments=10):
    """Sagging overhead cable between two points."""
    pts = []
    for i in range(segments + 1):
        t = i / segments
        p = [a + (b - a) * t for a, b in zip(start, end)]
        p[2] -= sag * 4 * t * (1 - t)
        pts.append(tuple(p))
    return tube(name, pts, radius, mat, sides=6, steps=2)


def grass(name, mat, loc=(0, 0, 0), blades=14, height=0.25, radius=0.08, seed=0):
    """One tuft of bent blades. Scatter it with instance()."""
    rng = random.Random(seed)
    verts, faces = [], []
    for _ in range(blades):
        a, r = rng.random() * math.tau, rng.random() * radius
        cx, cy = r * math.cos(a), r * math.sin(a)
        h, lean = height * rng.uniform(0.6, 1.2), rng.uniform(0.03, 0.12)
        px, py = -math.sin(a) * 0.008, math.cos(a) * 0.008
        mx, my = cx + math.cos(a) * lean * 0.3, cy + math.sin(a) * lean * 0.3
        k = len(verts)
        verts += [(cx - px, cy - py, 0), (cx + px, cy + py, 0),
                  (mx + px * 0.6, my + py * 0.6, h * 0.6), (mx - px * 0.6, my - py * 0.6, h * 0.6),
                  (cx + math.cos(a) * lean, cy + math.sin(a) * lean, h)]
        faces += [(k, k + 1, k + 2, k + 3), (k + 3, k + 2, k + 4)]
    o = from_pydata(name, verts, faces, mat, loc=loc)
    o['open_ok'] = True
    return o


def tree(name, bark, leaf, loc=(0, 0, 0), height=4.0, seed=0):
    """Tapered trunk, forked branches and irregular crown clumps. Returns the parts."""
    rng = random.Random(seed)
    x, y, z = loc
    h = height
    parts = [tube(f'{name}_trunk', [(x, y, z), (x + 0.03 * h, y, z + 0.3 * h), (x, y, z + 0.62 * h)],
                  0.045 * h, bark, taper=0.5)]
    for i in range(5):
        a = math.tau * i / 5 + rng.uniform(-0.3, 0.3)
        end = (x + math.cos(a) * 0.22 * h, y + math.sin(a) * 0.22 * h, z + rng.uniform(0.68, 0.82) * h)
        parts.append(tube(f'{name}_branch{i}', [(x, y, z + 0.5 * h), end], 0.018 * h, bark, taper=0.4))
        parts.append(rock(f'{name}_crown{i}', 0.17 * h, end, leaf, seed=seed + i, rough=0.4, sub=3))
    parts.append(rock(f'{name}_top', 0.2 * h, (x, y, z + 0.82 * h), leaf, seed=seed + 9, rough=0.4, sub=3))
    return parts


def bolt_ring(name, center, ring_radius, count, mat, bolt_radius=0.008, height=0.006, axis='Z'):
    """Evenly spaced hex bolt heads that share one mesh."""
    out = []
    for k in range(count):
        a = math.tau * k / count
        u, v = ring_radius * math.cos(a), ring_radius * math.sin(a)
        d = {'Z': (u, v, 0), 'Y': (u, 0, v), 'X': (0, u, v)}[axis]
        loc = tuple(c + o for c, o in zip(center, d))
        if not out:
            out.append(cylinder(f'{name}_0', bolt_radius, height, loc, mat, sides=6,
                                bev=bolt_radius * 0.15, axis=axis))
        else:
            out.append(instance(out[0], loc, name=f'{name}_{k}'))
    return out
