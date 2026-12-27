"""360 degree turntable video. Usage: -- model.blend out.mp4 [--size 640] [--frames 48] [--samples 12]"""
import argparse
import math
import os
import sys
import time

import bpy
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from studio.core import argv, bounds, open_blend  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument('blend')
ap.add_argument('out')
ap.add_argument('--size', type=int, default=360)
ap.add_argument('--frames', type=int, default=36)
ap.add_argument('--samples', type=int, default=8)
ap.add_argument('--seconds', type=int, default=220, help='pause after this long; rerun to continue')
a = ap.parse_args(argv())
open_blend(a.blend)
sc = bpy.context.scene
lo, hi = bounds()
lo, hi = Vector(lo), Vector(hi)
mid, radius = (lo + hi) / 2, max((hi - lo).length / 2, 0.01)

for o in [o for o in sc.objects if o.type in ('LIGHT', 'CAMERA')]:
    bpy.data.objects.remove(o)
for name, rot, power in (('key', (50, 0, -35), 2.5), ('fill', (65, 0, 70), 0.8), ('rim', (55, 0, 170), 1.5)):
    light = bpy.data.lights.new(name, 'SUN')
    light.energy = power
    o = bpy.data.objects.new(name, light)
    o.rotation_euler = [math.radians(v) for v in rot]
    sc.collection.objects.link(o)
world = bpy.data.worlds.new('w')
world.use_nodes = True
bg = world.node_tree.nodes['Background']
bg.inputs['Color'].default_value = (0.22, 0.23, 0.25, 1)
sc.world = world

cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam'))
sc.collection.objects.link(cam)
sc.camera = cam
cam.data.lens = 70
dist = radius / math.sin(cam.data.angle / 2) * 1.08
cam.data.clip_start, cam.data.clip_end = dist / 1000, dist * 10

sc.render.engine = 'CYCLES'
sc.cycles.samples = a.samples
sc.cycles.use_denoising = True
sc.render.resolution_x = sc.render.resolution_y = a.size
sc.render.use_persistent_data = True
frames = os.path.splitext(os.path.abspath(a.out))[0] + '_frames'
os.makedirs(frames, exist_ok=True)
# Frames older than the model belong to an earlier version of it.
for n in os.listdir(frames):
    if os.path.getmtime(os.path.join(frames, n)) < os.path.getmtime(a.blend):
        os.remove(os.path.join(frames, n))
names = [f'{i:04d}.png' for i in range(a.frames)]
start = time.time()
for i, n in enumerate(names):
    path = os.path.join(frames, n)
    if os.path.exists(path):
        continue
    if time.time() - start > a.seconds:
        print(f'PAUSED at frame {i}/{a.frames}: run the same command again to continue')
        sys.exit(3)
    t = math.tau * i / a.frames
    d = Vector((math.sin(t), -math.cos(t), 0.42)).normalized()
    cam.location = mid + d * dist
    cam.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler()
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)

# Join the frames into the video with Blender's own sequencer (no system ffmpeg needed).
sc.sequence_editor_create()
strip = sc.sequence_editor.sequences.new_image('turn', os.path.join(frames, names[0]), 1, 1)
for n in names[1:]:
    strip.elements.append(n)
strip.frame_final_duration = a.frames
sc.frame_start, sc.frame_end = 1, a.frames
sc.render.fps = 12
sc.view_settings.view_transform = 'Standard'      # frames are already tone mapped
sc.render.image_settings.file_format = 'FFMPEG'
sc.render.ffmpeg.format = 'MPEG4'
sc.render.ffmpeg.codec = 'H264'
sc.render.ffmpeg.constant_rate_factor = 'HIGH'
sc.render.filepath = os.path.abspath(a.out)
bpy.ops.render.render(animation=True)
print('saved', a.out)
