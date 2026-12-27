"""Rural Bangladeshi tin house. Shows: corrugated, weathered, wire, tree, grass instancing."""
import math
import random
from studio import *

W, D, PLINTH, WALL, PITCH, EAVE = 5.0, 3.6, 0.45, 2.4, 25.0, 0.45

reset()
mud = weathered('mud', '#9B7857', rough=0.93, dirt=0.3, bump=0.3, scale=3)
tin = weathered('tin_wall', '#8E989E', rough=0.45, metal=0.85, dirt=0.45, dirt_color='#6B3F22', scale=2)
roof = weathered('tin_roof', '#8A6E5C', rough=0.55, metal=0.7, variation=0.3, dirt=0.3, scale=1.5)
timber = wood('timber', '#8A5A34', '#4E3019')
paint = weathered('blue_paint', '#2F6F8F', rough=0.5, wear=0.8, wear_color='#7A5A3C')
iron = preset('dark_metal')
ground = terrain_mat()
bark = noisy('bark', '#4A3524', '#6B4E35', scale=12, bump=0.5)
leaf = noisy('leaf', '#2F5E24', '#4E7F2C', scale=5, rough=0.65)
blade = material('blade', '#5C8A34', 0.7)

box('ground', (14, 12, 0.2), (0, 0, -0.1), ground, bev=0.02)['below_ok'] = True
box('plinth', (W + 0.5, D + 0.5, PLINTH), (0, 0, PLINTH / 2), mud, bev=0.06, segments=3)
top = PLINTH + WALL
mid = PLINTH + WALL / 2
for y, t in ((-D / 2, 'front'), (D / 2, 'back')):
    corrugated(f'wall_{t}', W, WALL, tin, (0, y, mid), (90, 0, 0))
for x, t in ((-W / 2, 'left'), (W / 2, 'right')):
    corrugated(f'wall_{t}', D, WALL, tin, (x, 0, mid), (90, 0, 90))
    for y in (-D / 2, D / 2):
        cylinder(f'post_{t}_{y}', 0.07, WALL + 0.05, (x, y, mid), timber, sides=12)

tan = math.tan(math.radians(PITCH))
run = D / 2 + EAVE
ridge = top + D / 2 * tan
slope = run / math.cos(math.radians(PITCH))
for side, t in ((-1, 'front'), (1, 'back')):
    corrugated(f'roof_{t}', W + 2 * EAVE, slope, roof, (0, side * run / 2, ridge - run / 2 * tan + 0.03),
               (-side * PITCH, 0, 0))
tube('ridge_cap', [(-W / 2 - EAVE, 0, ridge + 0.04), (W / 2 + EAVE, 0, ridge + 0.04)], 0.06, roof)
for x in (-W / 2, W / 2):
    prism(f'gable_{x}', [(-D / 2, top - 0.02), (D / 2, top - 0.02), (0, ridge)], 0.03, (x, 0, 0), tin, axis='X')

box('door_frame', (1.06, 0.08, 2.08), (-0.9, -D / 2 - 0.02, PLINTH + 1.04), timber)
for i, x in enumerate((-1.14, -0.66)):
    box(f'door_leaf_{i}', (0.46, 0.05, 1.96), (x, -D / 2 - 0.06, PLINTH + 0.99), paint)
    torus(f'door_ring_{i}', 0.035, 0.006, (-0.9 + (i - 0.5) * 0.12, -D / 2 - 0.095, PLINTH + 1.0), iron, rot=(90, 0, 0))
box('step', (1.3, 0.4, 0.22), (-0.9, -D / 2 - 0.42, 0.11), mud, bev=0.04)
box('window_frame', (1.02, 0.08, 0.92), (1.2, -D / 2 - 0.02, PLINTH + 1.35), timber)
box('window_shutter', (0.88, 0.02, 0.78), (1.2, -D / 2 - 0.06, PLINTH + 1.35), paint)
for i in range(6):
    cylinder(f'grill_{i}', 0.009, 0.84, (0.85 + i * 0.14, -D / 2 - 0.085, PLINTH + 1.35), iron, sides=8, bev=0)

for x, t in ((-5.6, 'a'), (5.6, 'b')):
    cylinder(f'pole_{t}', 0.12, 5.2, (x, -4.2, 2.6), mud, top=0.08)
    box(f'crossarm_{t}', (0.08, 0.9, 0.08), (x, -4.2, 5.0), iron)
for y in (-4.55, -3.85):
    wire(f'cable_{y}', (-5.6, y, 5.06), (5.6, y, 5.06), iron, sag=0.35)

tree('mango', bark, leaf, (4.6, 2.6, 0), height=4.6, seed=3)

rng = random.Random(7)
tuft = grass('grass', blade, (-3.6, -2.6, 0))
placed = 0
while placed < 140:
    x, y = rng.uniform(-6.6, 6.6), rng.uniform(-5.6, 5.6)
    if abs(x) < W / 2 + 0.5 and -3.2 < y < D / 2 + 0.5:       # keep the house and yard clear
        continue
    instance(tuft, (x, y, 0), (0, 0, rng.uniform(0, 360)), rng.uniform(0.6, 1.3))
    placed += 1

save(argv()[0] if argv() else 'model.blend')
