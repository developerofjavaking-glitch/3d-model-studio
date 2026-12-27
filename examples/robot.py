"""Friendly robot, rigged, with a looping 'wave' animation. Shows: rigid skinning."""
from studio import *

reset()
shell = material('shell', '#E8ECEF', rough=0.25, coat=0.6)
accent = preset('plastic', 'accent', color='#F28C1B')
joint_mat, screen = preset('dark_metal'), material('screen', '#07090D', 0.08)
eye = material('eye_glow', '#35E0FF', emit=4.0)

bones = {
    'root': ((0, 0, 0), (0, 0, 0.3), None),
    'spine': ((0, 0, 0.55), (0, 0, 1.0), 'root'),
    'head': ((0, 0, 1.05), (0, 0, 1.45), 'spine'),
}
for s, t in ((-1, 'L'), (1, 'R')):
    bones[f'upper_arm_{t}'] = ((s * 0.32, 0, 0.94), (s * 0.40, 0, 0.70), 'spine')
    bones[f'forearm_{t}'] = ((s * 0.40, 0, 0.70), (s * 0.45, 0, 0.46), f'upper_arm_{t}')
    bones[f'leg_{t}'] = ((s * 0.13, 0, 0.55), (s * 0.13, 0, 0.08), 'root')
rig = armature('robot_rig', bones)


def on(bone, obj):
    bind_rigid(rig, obj, bone)


on('spine', box('torso', (0.48, 0.32, 0.46), (0, 0, 0.77), shell, bev=0.11, segments=6))
on('spine', box('chest_panel', (0.22, 0.03, 0.14), (0, -0.165, 0.82), screen, bev=0.012))
for i, x in enumerate((-0.055, 0, 0.055)):
    on('spine', sphere(f'button_{i}', 0.018, (x, -0.18, 0.82), eye if i == 1 else accent))
on('spine', cylinder('belt', 0.17, 0.07, (0, 0, 0.53), joint_mat, bev=0.015))
on('head', cylinder('neck', 0.075, 0.09, (0, 0, 1.035), joint_mat))
on('head', box('skull', (0.54, 0.38, 0.36), (0, 0, 1.26), shell, bev=0.14, segments=8))
on('head', box('face', (0.38, 0.05, 0.22), (0, -0.18, 1.26), screen, bev=0.024, segments=4))
for x, t in ((-0.085, 'L'), (0.085, 'R')):
    on('head', sphere(f'eye_{t}', 0.038, (x, -0.21, 1.275), eye, scale=(1, 0.4, 1.25)))
on('head', tube('antenna', [(0, 0, 1.43), (0, 0, 1.56)], 0.012, joint_mat))
on('head', sphere('antenna_tip', 0.035, (0, 0, 1.58), accent))

for s, t in ((-1, 'L'), (1, 'R')):
    on('head', cylinder(f'ear_{t}', 0.075, 0.06, (s * 0.285, 0, 1.26), accent, axis='X', bev=0.012))
    on(f'upper_arm_{t}', sphere(f'shoulder_{t}', 0.085, (s * 0.31, 0, 0.94), accent))
    on(f'upper_arm_{t}', tube(f'bicep_{t}', [(s * 0.32, 0, 0.93), (s * 0.40, 0, 0.70)], 0.05, shell))
    on(f'forearm_{t}', sphere(f'elbow_{t}', 0.058, (s * 0.40, 0, 0.70), joint_mat))
    on(f'forearm_{t}', tube(f'fore_{t}', [(s * 0.40, 0, 0.70), (s * 0.45, 0, 0.48)], 0.055, shell, taper=1.15))
    on(f'forearm_{t}', sphere(f'hand_{t}', 0.072, (s * 0.458, 0, 0.44), accent))
    on(f'leg_{t}', sphere(f'hip_{t}', 0.07, (s * 0.13, 0, 0.50), joint_mat))
    on(f'leg_{t}', tube(f'shin_{t}', [(s * 0.13, 0, 0.50), (s * 0.13, 0, 0.10)], 0.065, shell))
    on(f'leg_{t}', box(f'foot_{t}', (0.19, 0.28, 0.11), (s * 0.13, -0.035, 0.055), accent,
                       bev=0.05, segments=5))

# The +X arm (viewer's right) rises sideways and waves.
up, fore = 'upper_arm_R', 'forearm_R'
animate(rig, 'wave', {
    1:  {up: (0, 0, 0), fore: (0, 0, 0), 'head': (0, 0, 0)},
    12: {up: (0, -100, 0), fore: (0, -60, 0), 'head': (0, -8, 0)},
    20: {fore: (0, -25, 0)},
    28: {fore: (0, -70, 0)},
    36: {up: (0, -100, 0), fore: (0, -25, 0), 'head': (0, -8, 0)},
    48: {up: (0, 0, 0), fore: (0, 0, 0), 'head': (0, 0, 0)},
})

save(argv()[0] if argv() else 'model.blend')
