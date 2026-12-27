# The studio library

`from studio import *` (made importable by `scripts/run.py`). Angles in degrees, sizes in metres.

## Scene
`reset()`, `save(path)`, `open_blend(path)`, `argv()`, `bounds(objs=None)`

## Shapes (all return an object with `loc`, `mat`; most accept `rot`, `col`)
| call | use it for |
|---|---|
| `box(name, size, loc, mat, bev, segments)` | panels, furniture; large bev + segments gives soft shells |
| `cylinder(name, r, depth, loc, mat, sides, top, bev, axis)` | rods, buttons, cones |
| `sphere(name, r, loc, mat, scale, sub)` | joints, eyes, domes |
| `torus(name, major, minor, loc, mat)` | rings, rims, handles |
| `lathe(name, [(r, z), ...])` | vases, bottles, tyres, columns, lamps |
| `prism(name, points2d, depth, axis=)` | gables, brackets, logos of your own design |
| `loft(name, sections)` | car bodies, hulls, fuselages, torsos |
| `tube(name, path, radius, taper=)` | legs, pipes, cables, branches, tails |
| `gear(name, teeth, r, depth)` | gears and cogs |
| `rock(name, r, seed=, rough=)` | rocks, bushes, tree crowns |
| `terrain(name, size, res, height, fn=)` | landscapes and maps, watertight |

## Operations
`finish(o, width)` bevel + smooth + weighted normals. `mirror(o)` mirrored copy across a world plane.
`instance(o, loc)` linked copy. `radial_array(o, n, radius)`, `linear_array(o, n, step)`.
`boolean(target, cutter, op)`, `join(objs, name)`, `parent(child, parent)`.

## Rig and animation
`armature(name, {bone: (head, tail, parent)})`, `bind_rigid(arm, obj, bone)`,
`bind_auto(arm, mesh)`, `animate(arm, clip, {frame: {bone: (x, y, z)}})`. Angles are about model axes.
One clip per file is exported reliably; make separate builds for extra clips.

## Habits that prevent defects
- Cut openings with a cutter only as deep as needed. A through-cut can split a body in two.
- Let touching parts overlap by a few millimetres; a gap shows as floating.
- Bevel radius below half the thinnest dimension.
- Set `obj['open_ok'] = True` for intentional open meshes, `obj['below_ok'] = True` below ground.
- Build repeated things with `instance` so files stay small.
- For anything the library lacks, use `from_pydata`, `from_bmesh` or plain bpy.

## Realism helpers (studio.realism)
| call | use it for |
|---|---|
| `organic(name, parts, mat, voxel)` | fused skin for people, animals, birds, fish |
| `corrugated(name, width, length, mat, loc, rot)` | tin roof and wall sheets |
| `wire(name, start, end, mat, sag)` | sagging overhead cables |
| `grass(name, mat)` + `instance` | ground cover |
| `tree(name, bark, leaf, loc, height, seed)` | broadleaf trees |
| `bolt_ring(name, center, ring_radius, count, mat, axis=)` | fasteners |

## Extra helpers
| call | use it for |
|---|---|
| `corrugated_panel(name, width, length, wave_amp, wave_pitch, thickness, loc, rot, mat)` | solid (watertight) tin sheet, use for 3D print |
| `catenary_wire(name, p_start, p_end, sag, radius, mat=)` | heavier power cables |
| `grass_clump(name, blades, height, radius, mat=, seed=)` | flat-blade grass for instancing |
| `tin(weathered=)`, `water_rippled()`, `terrain_blend()`, `striped_or_spotted(mode=)` | ready procedural materials |
