"""Six orthographic views + perspective, plus one contact sheet per mode.
Usage: -- model.blend outdir [--size 512] [--samples 16] [--modes color,clay,wire]"""
import argparse
import math
import os
import sys

import bpy
import numpy as np
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from studio.core import argv, open_blend, bounds  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument('blend')
ap.add_argument('out')
ap.add_argument('--size', type=int, default=512)
ap.add_argument('--samples', type=int, default=16)
ap.add_argument('--modes', default='color,clay,hero')
a = ap.parse_args(argv())
open_blend(a.blend)
out = os.path.abspath(a.out)
os.makedirs(out, exist_ok=True)
sc = bpy.context.scene

lo, hi = bounds()
mid, size = (lo + hi) / 2, max(hi - lo)
radius = (hi - lo).length / 2
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam'))
sc.collection.objects.link(cam)
sc.camera = cam
cam.data.clip_start, cam.data.clip_end = size / 100, size * 100
for i, (rot, power) in enumerate([((50, 0, 35), 3.0), ((60, 0, -70), 1.2), ((35, 0, 180), 1.5)]):
    sun = bpy.data.objects.new(f'sun{i}', bpy.data.lights.new(f'sun{i}', 'SUN'))
    sun.data.energy, sun.rotation_euler = power, [math.radians(v) for v in rot]
    sc.collection.objects.link(sun)
world = bpy.data.worlds.new('studio')
sc.world = world
world.use_nodes = True
world.node_tree.nodes['Background'].inputs[0].default_value = (0.22, 0.23, 0.25, 1)
sc.render.engine = 'CYCLES'
sc.cycles.samples = a.samples
sc.cycles.use_denoising = True
sc.render.resolution_x = sc.render.resolution_y = a.size

views = {'persp': (0.8, -1, 0.55), 'front': (0, -1, 0), 'right': (1, 0, 0), 'back': (0, 1, 0),
         'left': (-1, 0, 0), 'top': (0, 0, 1), 'bottom': (0, 0, -1), 'persp_back': (-0.8, 1, 0.55)}


def clay(wire):
    m = bpy.data.materials.new('wire' if wire else 'clay')
    m.use_nodes = True
    n, l = m.node_tree.nodes, m.node_tree.links
    b = n['Principled BSDF']
    b.inputs['Base Color'].default_value = (0.45, 0.45, 0.45, 1)
    if wire:
        wf, mix, black = (n.new('ShaderNodeWireframe'), n.new('ShaderNodeMixShader'),
                          n.new('ShaderNodeEmission'))
        wf.use_pixel_size = True
        black.inputs[0].default_value = (0, 0, 0, 1)
        l.new(wf.outputs[0], mix.inputs[0])
        l.new(b.outputs[0], mix.inputs[1])
        l.new(black.outputs[0], mix.inputs[2])
        l.new(mix.outputs[0], n['Material Output'].inputs['Surface'])
    return m


def sheet(paths, target, cols=4):
    rows, s = math.ceil(len(paths) / cols), a.size
    canvas = np.ones((rows * s, cols * s, 4), dtype=np.float32)
    for i, path in enumerate(paths):
        img = bpy.data.images.load(path)
        buf = np.empty(s * s * 4, dtype=np.float32)
        img.pixels.foreach_get(buf)
        r, c = rows - 1 - i // cols, i % cols           # image rows start at the bottom
        canvas[r * s:(r + 1) * s, c * s:(c + 1) * s] = buf.reshape(s, s, 4)
        bpy.data.images.remove(img)
    result = bpy.data.images.new('sheet', cols * s, rows * s, alpha=True)
    result.pixels.foreach_set(canvas.ravel())
    result.filepath_raw, result.file_format = target, 'PNG'
    result.save()


def hero():
    """One beauty shot: soft three-point light, contact shadow on a floor, AgX tone mapping."""
    sc.view_layers[0].material_override = None
    for o in list(sc.collection.objects):
        if o.type == 'LIGHT' and o.name.startswith('sun'):
            o.hide_render = True
    floor = bpy.data.meshes.new('floor')
    s = size * 30
    z = lo.z - size * 0.0005
    floor.from_pydata([(-s, -s, z), (s, -s, z), (s, s, z), (-s, s, z)], [], [(0, 1, 2, 3)])
    fm = bpy.data.materials.new('floor')
    fm.use_nodes = True
    fm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (0.18, 0.18, 0.19, 1)
    floor.materials.append(fm)
    sc.collection.objects.link(bpy.data.objects.new('floor', floor))
    for name, direction, watts, warm in (('key', (-0.6, -0.8, 0.9), 45, (1, 0.93, 0.85)),
                                         ('fill', (1, -0.4, 0.3), 12, (0.82, 0.89, 1)),
                                         ('rim', (0.3, 1, 0.8), 35, (1, 1, 1))):
        light = bpy.data.lights.new(name, 'AREA')
        light.energy, light.color, light.size = watts * size * size, warm, size
        o = bpy.data.objects.new(name, light)
        d = Vector(direction).normalized()
        o.location = mid + d * size * 2
        o.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler()
        sc.collection.objects.link(o)
    sc.view_settings.view_transform = 'AgX'
    sc.cycles.samples = a.samples * 4
    sc.render.resolution_x = sc.render.resolution_y = a.size * 2
    d = Vector((0.8, -1, 0.45)).normalized()
    cam.data.type, cam.data.lens = 'PERSP', 85
    cam.location = mid + d * (radius / math.sin(cam.data.angle / 2) * 1.05)
    cam.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler()
    sc.render.filepath = os.path.join(out, 'hero.png')
    bpy.ops.render.render(write_still=True)
    print('sheet', sc.render.filepath)


modes = a.modes.split(',')
for mode in [m for m in modes if m != 'hero']:
    sc.view_layers[0].material_override = None if mode == 'color' else clay(mode == 'wire')
    paths = []
    for name, direction in views.items():
        d = Vector(direction).normalized()
        persp = name.startswith('persp')
        cam.data.type = 'PERSP' if persp else 'ORTHO'
        cam.data.lens = 70
        cam.data.ortho_scale = size * 1.12
        dist = radius / math.sin(cam.data.angle / 2) * 1.02 if persp else size * 3
        cam.location = mid + d * dist
        cam.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler()
        sc.render.filepath = os.path.join(out, f'{mode}_{name}.png')
        bpy.ops.render.render(write_still=True)
        paths.append(sc.render.filepath)
    sheet(paths, os.path.join(out, f'sheet_{mode}.png'))
    print('sheet', os.path.join(out, f'sheet_{mode}.png'))
if 'hero' in modes:          # last, because it changes the lighting
    hero()
