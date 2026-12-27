"""Watertight mesh generators. All sizes in metres."""
import math
import random

import bmesh
from mathutils import Vector, Matrix, noise

from .core import from_bmesh, finish, smooth

__all__ = ['box', 'cylinder', 'sphere', 'torus', 'lathe', 'prism', 'loft', 'tube',
           'gear', 'rock', 'terrain', 'catmull_rom',
           'corrugated_panel', 'catenary_wire', 'grass_clump']


def box(name, size, loc=(0, 0, 0), mat=None, bev=0.008, segments=2, **kw):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1)
    bmesh.ops.scale(bm, vec=size, verts=bm.verts)
    return finish(from_bmesh(name, bm, mat, loc, **kw), bev, segments)


def cylinder(name, radius, depth, loc=(0, 0, 0), mat=None, sides=32, top=None,
             bev=0.004, axis='Z', **kw):
    """Cylinder, or a truncated cone when `top` (top radius) is given."""
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=sides, radius1=radius,
                          radius2=radius if top is None else top, depth=depth)
    if axis == 'X':
        bmesh.ops.rotate(bm, verts=bm.verts, matrix=Matrix.Rotation(math.pi / 2, 3, 'Y'))
    elif axis == 'Y':
        bmesh.ops.rotate(bm, verts=bm.verts, matrix=Matrix.Rotation(-math.pi / 2, 3, 'X'))
    return finish(from_bmesh(name, bm, mat, loc, **kw), bev)


def sphere(name, radius, loc=(0, 0, 0), mat=None, scale=(1, 1, 1), sub=4, **kw):
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=radius)
    bmesh.ops.scale(bm, vec=scale, verts=bm.verts)
    return smooth(from_bmesh(name, bm, mat, loc, **kw), 60)


def _bridge(bm, rings, close_u=True):
    for a, b in zip(rings, rings[1:]):
        n = len(a)
        for i in range(n if close_u else n - 1):
            j = (i + 1) % n
            quad = [a[i], a[j], b[j], b[i]]
            quad = list(dict.fromkeys(quad))          # collapse poles
            if len(quad) > 2:
                bm.faces.new(quad)


def _cap(bm, ring):
    if len(set(ring)) > 2:
        bm.faces.new(ring)


def torus(name, major, minor, loc=(0, 0, 0), mat=None, sides=48, tube_sides=16, **kw):
    bm = bmesh.new()
    rings = []
    for i in range(sides):
        a = math.tau * i / sides
        rings.append([bm.verts.new(((major + minor * math.cos(b)) * math.cos(a),
                                    (major + minor * math.cos(b)) * math.sin(a),
                                    minor * math.sin(b)))
                      for b in (math.tau * j / tube_sides for j in range(tube_sides))])
    _bridge(bm, rings + [rings[0]])
    return smooth(from_bmesh(name, bm, mat, loc, **kw), 60)


def lathe(name, profile, loc=(0, 0, 0), mat=None, sides=48, angle=35, **kw):
    """Revolve [(radius, z), ...] round Z: vases, bottles, wheels, columns, lamps.
    Order the profile bottom to top. Radius 0 at an end closes it with a pole."""
    bm = bmesh.new()
    rings = []
    for r, z in profile:
        if r <= 1e-6:
            rings.append([bm.verts.new((0, 0, z))] * sides)
        else:
            rings.append([bm.verts.new((r * math.cos(math.tau * i / sides),
                                        r * math.sin(math.tau * i / sides), z))
                          for i in range(sides)])
    _bridge(bm, rings)
    _cap(bm, rings[0])
    _cap(bm, rings[-1])
    return smooth(from_bmesh(name, bm, mat, loc, **kw), angle)


def prism(name, points, depth, loc=(0, 0, 0), mat=None, axis='Y', bev=0.005, **kw):
    """Extrude a 2D outline. axis='Y': points are (x, z); 'Z': (x, y); 'X': (y, z)."""
    to3d = {'Y': lambda u, v, d: (u, d, v), 'Z': lambda u, v, d: (u, v, d),
            'X': lambda u, v, d: (d, u, v)}[axis]
    bm = bmesh.new()
    rings = [[bm.verts.new(to3d(u, v, d)) for u, v in points] for d in (-depth / 2, depth / 2)]
    _bridge(bm, rings)
    _cap(bm, rings[0])
    _cap(bm, rings[1])
    return finish(from_bmesh(name, bm, mat, loc, **kw), bev)


def loft(name, sections, loc=(0, 0, 0), mat=None, angle=40, **kw):
    """Skin through cross-sections (lists of 3D points, all the same length).
    Use for car bodies, hulls, fuselages and limbs."""
    if len({len(s) for s in sections}) != 1:
        raise ValueError('all sections need the same number of points')
    bm = bmesh.new()
    rings = [[bm.verts.new(p) for p in s] for s in sections]
    _bridge(bm, rings)
    _cap(bm, rings[0])
    _cap(bm, rings[-1])
    return smooth(from_bmesh(name, bm, mat, loc, **kw), angle)


def catmull_rom(points, steps=8):
    """Smooth curve through the control points."""
    p = [Vector(x) for x in points]
    p = [2 * p[0] - p[1]] + p + [2 * p[-1] - p[-2]]
    out = []
    for i in range(1, len(p) - 2):
        a, b, c, d = p[i - 1:i + 3]
        for s in range(steps):
            t = s / steps
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t
                              + (3 * b - a - 3 * c + d) * t ** 3))
    out.append(p[-2])
    return out


def tube(name, points, radius, mat=None, sides=12, taper=1.0, steps=8, loc=(0, 0, 0), **kw):
    """Pipe, cable, branch, tail or handle along a smooth path."""
    path = catmull_rom(points, steps)
    bm = bmesh.new()
    rings, normal, prev = [], None, None
    for i, p in enumerate(path):
        t = (path[min(i + 1, len(path) - 1)] - path[max(i - 1, 0)]).normalized()
        if normal is None:
            normal = t.orthogonal().normalized()
        else:
            normal = prev.rotation_difference(t) @ normal     # parallel transport: no twist
        prev = t
        side = t.cross(normal).normalized()
        r = radius * (1 + (taper - 1) * i / (len(path) - 1))
        rings.append([bm.verts.new(p + normal * (r * math.cos(math.tau * k / sides))
                                   + side * (r * math.sin(math.tau * k / sides)))
                      for k in range(sides)])
    _bridge(bm, rings)
    _cap(bm, rings[0])
    _cap(bm, rings[-1])
    return smooth(from_bmesh(name, bm, mat, loc, **kw), 45)


def gear(name, teeth, radius, depth, tooth=None, loc=(0, 0, 0), mat=None, **kw):
    tooth = tooth or radius * 0.14
    pts = []
    for i in range(teeth):
        for frac, r in ((0.0, radius), (0.2, radius + tooth), (0.45, radius + tooth), (0.65, radius)):
            a = math.tau * (i + frac) / teeth
            pts.append((r * math.cos(a), r * math.sin(a)))
    return prism(name, pts, depth, loc, mat, axis='Z', bev=depth * 0.06, **kw)


def rock(name, radius, loc=(0, 0, 0), mat=None, seed=0, rough=0.35, sub=4, **kw):
    """Also good for foliage clumps (rough about 0.25)."""
    rng = random.Random(seed)
    offset = Vector((rng.random() * 99, rng.random() * 99, rng.random() * 99))
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=radius)
    for v in bm.verts:
        v.co *= 1 + rough * noise.fractal(v.co / radius * 1.6 + offset, 1.0, 2.0, 4)
    return smooth(from_bmesh(name, bm, mat, loc, **kw), 30)


def terrain(name, size, res, height, loc=(0, 0, 0), mat=None, base=0.2, seed=0, fn=None, **kw):
    """Watertight heightfield block. fn(x, y) -> z overrides the noise (use for real DEM data)."""
    off = Vector((seed * 13.7, seed * 7.3, 0))
    if fn is None:
        def fn(x, y):
            return max(0.0, noise.fractal(Vector((x, y, 0)) / size * 3 + off, 1.0, 2.0, 5)) * height
    bm = bmesh.new()
    xs = [-size / 2 + size * i / res for i in range(res + 1)]
    top = [[bm.verts.new((x, y, fn(x, y))) for x in xs] for y in xs]
    _bridge(bm, top, close_u=False)
    edge = (top[0] + [r[-1] for r in top[1:]] + top[-1][-2::-1] + [r[0] for r in top[-2:0:-1]])
    low = [bm.verts.new((v.co.x, v.co.y, -base)) for v in edge]
    _bridge(bm, [low, edge])
    _cap(bm, low)
    return smooth(from_bmesh(name, bm, mat, loc, **kw), 50)


def corrugated_panel(name, width, length, wave_amp=0.018, wave_pitch=0.08, thickness=0.006,
                     loc=(0, 0, 0), rot=(0, 0, 0), mat=None, col=None):
    """Wavy corrugated tin sheet for roofs, walls, slums and market awnings."""
    segs_x = max(24, int(width / wave_pitch) * 6)
    segs_y = 2
    bm = bmesh.new()
    top_rows = []
    for j in range(segs_y + 1):
        y = -length / 2 + length * j / segs_y
        row = []
        for i in range(segs_x + 1):
            x = -width / 2 + width * i / segs_x
            z = wave_amp * math.sin(2.0 * math.pi * x / wave_pitch)
            row.append(bm.verts.new((x, y, z)))
        top_rows.append(row)
    bot_rows = []
    for j in range(segs_y + 1):
        row = []
        for i in range(segs_x + 1):
            v = top_rows[j][i]
            row.append(bm.verts.new((v.co.x, v.co.y, v.co.z - thickness)))
        bot_rows.append(row)
    for j in range(segs_y):
        for i in range(segs_x):
            bm.faces.new((top_rows[j][i], top_rows[j][i + 1],
                          top_rows[j + 1][i + 1], top_rows[j + 1][i]))
            bm.faces.new((bot_rows[j][i], bot_rows[j + 1][i],
                          bot_rows[j + 1][i + 1], bot_rows[j][i + 1]))
    # Close perimeter edges for watertight solid panel
    for i in range(segs_x):
        bm.faces.new((bot_rows[0][i], bot_rows[0][i + 1], top_rows[0][i + 1], top_rows[0][i]))
        bm.faces.new((top_rows[-1][i], top_rows[-1][i + 1], bot_rows[-1][i + 1], bot_rows[-1][i]))
    for j in range(segs_y):
        bm.faces.new((top_rows[j][0], top_rows[j + 1][0], bot_rows[j + 1][0], bot_rows[j][0]))
        bm.faces.new((bot_rows[j][-1], bot_rows[j + 1][-1], top_rows[j + 1][-1], top_rows[j][-1]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return smooth(from_bmesh(name, bm, mat, loc, rot=rot, col=col), 55)


def catenary_wire(name, p_start, p_end, sag=0.45, radius=0.012, mat=None, col=None,
                  segments=14, sides=8):
    """Sagging overhead cable between two 3D points (electric poles, clotheslines)."""
    a, b = Vector(p_start), Vector(p_end)
    pts = []
    for i in range(segments + 1):
        t = i / segments
        p = a.lerp(b, t)
        p.z -= sag * 4.0 * t * (1.0 - t)
        pts.append(p)
    return tube(name, pts, radius, mat=mat, sides=sides, steps=2, col=col)


def grass_clump(name, blades=9, height=0.28, radius=0.14, mat=None, col=None, seed=0):
    """Multi-blade tapered grass clump ready for instancing across fields and yards."""
    rng = random.Random(seed)
    bm = bmesh.new()
    for _ in range(blades):
        ang = rng.uniform(0.0, math.tau)
        dist = rng.uniform(0.0, radius)
        bx, by = math.cos(ang) * dist, math.sin(ang) * dist
        bh = height * rng.uniform(0.7, 1.25)
        bw = 0.016 * rng.uniform(0.8, 1.2)
        lean_x = math.cos(ang) * bh * rng.uniform(0.12, 0.32)
        lean_y = math.sin(ang) * bh * rng.uniform(0.12, 0.32)
        px, py = -math.sin(ang) * bw, math.cos(ang) * bw
        v0 = bm.verts.new((bx - px, by - py, 0.0))
        v1 = bm.verts.new((bx + px, by + py, 0.0))
        v2 = bm.verts.new((bx + px * 0.6 + lean_x * 0.4, by + py * 0.6 + lean_y * 0.4, bh * 0.55))
        v3 = bm.verts.new((bx - px * 0.6 + lean_x * 0.4, by - py * 0.6 + lean_y * 0.4, bh * 0.55))
        tip = bm.verts.new((bx + lean_x, by + lean_y, bh))
        bm.faces.new((v0, v1, v2, v3))
        bm.faces.new((v3, v2, tip))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return smooth(from_bmesh(name, bm, mat, col=col), 60)


