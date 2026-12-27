"""Country cottage with garden. Shows: prism, booleans, instancing, brick and noise materials."""
import math
import random
from studio import *

W, D, H, ROOF, WALL_T = 4.6, 3.6, 2.5, 1.5, 0.2

reset()
walls = brick('brickwork', scale=3.2)
roof_mat = noisy('slate', '#2C333D', '#485360', scale=7, rough=0.7, bump=0.6)
timber = wood('timber', '#8A5A33', '#4E301A')
stone = noisy('stone', '#77736B', '#A39D91', scale=5, rough=0.9, bump=0.8)
grass = noisy('grass', '#35661F', '#5F9436', scale=3, rough=0.95, bump=0.5)
glass = material('pane', '#8FB7CC', rough=0.05, metal=0.5)
white, brass = material('frame', '#EDE9DF', 0.5), preset('gold', 'brass')
leaf = noisy('leaves', '#2E5E1E', '#5E8F2E', scale=6, rough=0.8, bump=0.7)

box('ground', (9, 8, 0.2), (0, 0, -0.1), grass, bev=0.03)['below_ok'] = True
box('plinth', (W + 0.2, D + 0.2, 0.25), (0, 0, 0.125), stone, bev=0.02)
house = box('walls', (W, D, H), (0, 0, 0.25 + H / 2), walls, bev=0)
for x in (-1.35, 1.35):
    boolean(house, box('cut', (0.9, D + 1, 0.95), (x, 0, 1.65), walls, bev=0))
top = 0.25 + H
prism('gables', [(-W / 2, top), (W / 2, top), (0, top + ROOF)], D, mat=walls, axis='Y', bev=0)

slope = math.hypot(W / 2 + 0.35, ROOF * (1 + 0.35 / (W / 2)))
pitch = math.degrees(math.atan2(ROOF, W / 2))
for s, tag in ((-1, 'L'), (1, 'R')):
    cx = s * (W / 4 + 0.17)
    box(f'roof_{tag}', (slope, D + 0.55, 0.12), (cx, 0, top + ROOF / 2 - 0.02), roof_mat,
        rot=(0, s * pitch, 0))
box('ridge', (0.2, D + 0.6, 0.12), (0, 0, top + ROOF + 0.07), stone, bev=0.04)
box('chimney', (0.45, 0.45, 1.3), (1.25, 0.7, top + 1.15), walls)
box('chimney_cap', (0.57, 0.57, 0.1), (1.25, 0.7, top + 1.84), stone, bev=0.02)

for x in (-1.35, 1.35):
    for s, tag in ((-1, 'front'), (1, 'back')):
        y, n = s * (D / 2 - 0.08), f'{tag}_{"L" if x < 0 else "R"}'
        box(f'pane_{n}', (0.9, 0.04, 0.95), (x, y, 1.65), glass, bev=0)
        for dx, dz, w, h in ((0, 0.49, 1.02, 0.08), (0, -0.49, 1.02, 0.08), (-0.47, 0, 0.08, 1.0),
                             (0.47, 0, 0.08, 1.0), (0, 0, 0.04, 0.95), (0, 0, 0.9, 0.04)):
            box(f'frame_{n}_{dx}_{dz}_{w}', (w, 0.14, h), (x + dx, s * (D / 2 - 0.02), 1.65 + dz), white)
        box(f'sill_{n}', (1.15, 0.22, 0.08), (x, s * (D / 2 + 0.06), 1.08), stone)

front = -D / 2
box('door_frame', (1.05, 0.08, 1.95), (0, front - 0.02, 1.2), white)
box('door', (0.88, 0.08, 1.85), (0, front - 0.05, 1.17), timber, bev=0.012)
sphere('knob', 0.045, (0.3, front - 0.12, 1.15), brass)
box('step', (1.4, 0.55, 0.14), (0, front - 0.33, 0.07), stone, bev=0.025)
box('awning', (1.5, 0.6, 0.08), (0, front - 0.25, 2.32), roof_mat, rot=(14, 0, 0))

rng = random.Random(7)
for i in range(4):
    box(f'path_{i}', (0.7 + rng.random() * 0.2, 0.34, 0.05),
        (rng.uniform(-0.08, 0.08), front - 0.85 - i * 0.42, 0.015), stone, bev=0.02)
post = box('post_0', (0.07, 0.07, 0.6), (-4.3, -3.8, 0.3), white)
for i, x in enumerate([-4.3 + 0.36 * k for k in range(1, 10)] + [1.06 + 0.36 * k for k in range(10)]):
    instance(post, (x, -3.8, 0.3), name=f'post_{i + 1}')
for i, x in enumerate((-2.68, 2.68)):
    for j, z in enumerate((0.22, 0.46)):
        box(f'fence_rail_{i}_{j}', (3.3, 0.04, 0.06), (x, -3.8, z), white)
for i, (x, y, r) in enumerate([(-3.4, 0.9, 0.85), (3.45, -0.6, 0.65)]):
    tube(f'trunk_{i}', [(x, y, 0), (x + 0.05, y, 0.8), (x, y, 1.6)], 0.16, timber, taper=0.6)
    rock(f'crown_{i}', r, (x, y, 1.6 + r * 0.6), leaf, seed=i, rough=0.28)
for i, x in enumerate((-2.0, -1.4, -0.85, 0.85, 1.4, 2.0)):
    rock(f'bush_{i}', 0.28, (x, front - 0.34, 0.27), leaf, seed=10 + i, rough=0.25, sub=3)

save(argv()[0] if argv() else 'model.blend')
