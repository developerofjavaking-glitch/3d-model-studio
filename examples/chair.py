"""Wooden dining chair, real size (seat height 0.46 m). Shows: tubes, procedural wood, fabric."""
from studio import *

SEAT_W, SEAT_D, SEAT_H, TOP_H, LEG = 0.44, 0.43, 0.46, 0.94, 0.022

reset()
oak = wood('oak')
cushion = noisy('linen', '#6F7F8C', '#8D9BA6', scale=90, rough=0.95, bump=0.4)
x, y = SEAT_W / 2 - 0.03, SEAT_D / 2 - 0.03

for sx, side in ((-1, 'L'), (1, 'R')):
    tube(f'front_leg_{side}', [(sx * x, -y, 0), (sx * x, -y, SEAT_H - 0.02)],
         LEG * 0.8, oak, taper=1.3)
    tube(f'back_post_{side}', [(sx * x, y + 0.04, 0), (sx * x, y, SEAT_H - 0.03),
                               (sx * x, y + 0.02, 0.70), (sx * x, y + 0.065, TOP_H)], LEG, oak)
    tube(f'side_stretcher_{side}', [(sx * x, -y, 0.17), (sx * x, y + 0.02, 0.17)], 0.011, oak)
    box(f'side_apron_{side}', (0.022, 2 * y, 0.055), (sx * x, 0, SEAT_H - 0.045), oak)

tube('mid_stretcher', [(-x, 0, 0.17), (x, 0, 0.17)], 0.011, oak)
box('front_apron', (2 * x, 0.022, 0.055), (0, -y, SEAT_H - 0.045), oak)
box('back_apron', (2 * x, 0.022, 0.055), (0, y, SEAT_H - 0.045), oak)
box('seat', (SEAT_W, SEAT_D, 0.035), (0, 0, SEAT_H - 0.0175), oak, bev=0.008, segments=3)
box('cushion', (SEAT_W - 0.08, SEAT_D - 0.09, 0.04), (0, -0.012, SEAT_H + 0.018), cushion,
    bev=0.017, segments=5)
tube('crest_rail', [(-x, y + 0.063, 0.91), (0, y + 0.09, 0.925), (x, y + 0.063, 0.91)],
     0.026, oak, sides=16)
tube('lumbar_rail', [(-x, y + 0.012, 0.62), (0, y + 0.033, 0.62), (x, y + 0.012, 0.62)], 0.014, oak)
for i, sx in enumerate((-0.09, 0.0, 0.09)):
    tube(f'slat_{i}', [(sx, y + 0.028, 0.62), (sx, y + 0.045, 0.75), (sx, y + 0.078, 0.92)],
         0.011, oak)

save(argv()[0] if argv() else 'model.blend')
