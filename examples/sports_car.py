"""Stylised original sports car. Front faces -Y. Shows: loft, booleans, lathe, mirror."""
import math
from studio import *

# (y, half_width, bottom_z, top_z)
BODY = [(-2.15, 0.55, 0.30, 0.52), (-2.00, 0.80, 0.22, 0.62), (-1.55, 0.92, 0.19, 0.73),
        (-0.80, 0.90, 0.19, 0.82), (0.00, 0.89, 0.19, 0.87), (0.80, 0.93, 0.19, 0.91),
        (1.45, 0.94, 0.20, 0.92), (1.95, 0.86, 0.27, 0.89), (2.12, 0.72, 0.36, 0.82)]
CABIN = [(-0.75, 0.70, 0.78, 0.84), (-0.30, 0.68, 0.78, 1.10), (0.20, 0.64, 0.80, 1.24),
         (0.70, 0.62, 0.82, 1.22), (1.45, 0.52, 0.84, 0.95)]
AXLES, WHEEL_R, WHEEL_W, TRACK = (-1.35, 1.35), 0.36, 0.28, 0.80


def section(y, hw, z0, z1, n=24, power=0.45, tumble=0.0):
    """Superellipse cross-section; tumble narrows the upper half."""
    pts, cz, hz = [], (z0 + z1) / 2, (z1 - z0) / 2
    for i in range(n):
        a = math.tau * i / n
        c, s = math.cos(a), math.sin(a)
        w = hw * (1 - tumble * max(0, s))
        pts.append((math.copysign(abs(c) ** power, c) * w, y, cz + math.copysign(abs(s) ** power, s) * hz))
    return pts


reset()
paint = preset('car_paint')
glass = material('window', '#16222B', rough=0.04, metal=0.6)
black, rubber = material('trim', '#101113', 0.5), preset('rubber')
rim, disc = preset('chrome'), preset('steel')
head = material('headlight', '#F4F8FF', 0.1, emit=3.0)
tail = material('taillight', '#FF1505', 0.2, emit=2.5)

body = loft('body', [section(*s) for s in BODY], mat=paint)
for y in AXLES:
    for x in (-1.0, 1.0):              # one cutter per side, so the middle stays solid
        boolean(body, cylinder('cut', WHEEL_R + 0.07, 0.8, (x, y, WHEEL_R), black, sides=48,
                               axis='X', bev=0))
smooth(body, 40)
loft('cabin', [section(*s, power=0.55, tumble=0.28) for s in CABIN], mat=glass)
loft('roof', [section(y, w, a, b, power=0.55) for y, w, a, b in
              ((-0.02, 0.44, 1.14, 1.19), (0.30, 0.48, 1.20, 1.265), (0.85, 0.45, 1.16, 1.23))],
     mat=paint)


def wheel(x, y, tag):
    side = 1 if x > 0 else -1
    rot = (0, 90 * side, 0)           # local +Z points outward
    w = WHEEL_W / 2
    lathe(f'tyre_{tag}', [(0.25, -w), (0.33, -w), (WHEEL_R, -w + 0.05), (WHEEL_R, w - 0.05),
                          (0.33, w), (0.25, w), (0.245, w - 0.02), (0.245, -w + 0.02), (0.25, -w)],
          (x, y, WHEEL_R), rubber, rot=rot)
    lathe(f'barrel_{tag}', [(0, -0.10), (0.248, -0.10), (0.248, 0.02), (0, 0.02)],
          (x, y, WHEEL_R), black, rot=rot)
    torus(f'rim_lip_{tag}', 0.238, 0.017, (x + side * 0.11, y, WHEEL_R), rim, rot=(0, 90, 0))
    cylinder(f'brake_{tag}', 0.17, 0.03, (x + side * 0.035, y, WHEEL_R), disc, axis='X')
    cylinder(f'hub_{tag}', 0.055, 0.12, (x + side * 0.08, y, WHEEL_R), rim, axis='X', bev=0.008)
    for k in range(5):
        a = math.tau * k / 5
        end = (x + side * 0.11, y + math.cos(a) * 0.235, WHEEL_R + math.sin(a) * 0.235)
        tube(f'spoke_{tag}_{k}', [(x + side * 0.10, y, WHEEL_R), end], 0.022, rim, taper=0.8, steps=2)
    cylinder(f'axle_{tag}', 0.03, abs(x), (x / 2, y, WHEEL_R), black, axis='X', bev=0)


for i, y in enumerate(AXLES):
    for x, s in ((-TRACK, 'L'), (TRACK, 'R')):
        wheel(x, y, f'{"F" if i == 0 else "R"}{s}')

for x, s in ((-1, 'L'), (1, 'R')):
    box(f'headlight_{s}', (0.28, 0.10, 0.07), (x * 0.52, -2.055, 0.53), head, bev=0.03, segments=4)
    box(f'taillight_{s}', (0.34, 0.06, 0.07), (x * 0.45, 2.115, 0.70), tail, bev=0.02)
    tube(f'mirror_stalk_{s}', [(x * 0.66, -0.48, 0.86), (x * 0.92, -0.45, 0.95)], 0.022, black)
    sphere(f'mirror_{s}', 0.09, (x * 0.96, -0.45, 0.96), paint, scale=(1.3, 0.8, 0.75))
    box(f'side_skirt_{s}', (0.08, 1.85, 0.09), (x * 0.86, 0, 0.23), black, bev=0.025)
    cylinder(f'exhaust_{s}', 0.065, 0.20, (x * 0.42, 2.09, 0.39), rim, axis='Y')
    box(f'wing_post_{s}', (0.04, 0.10, 0.16), (x * 0.52, 1.88, 0.95), black)
box('wing', (1.55, 0.28, 0.04), (0, 1.90, 1.045), black, bev=0.015)
box('splitter', (1.35, 0.30, 0.05), (0, -2.03, 0.23), black, bev=0.015)
box('grille', (0.70, 0.08, 0.14), (0, -2.12, 0.39), black, bev=0.03)

save(argv()[0] if argv() else 'model.blend')
