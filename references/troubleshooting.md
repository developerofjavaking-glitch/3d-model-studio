# Troubleshooting

| symptom | fix |
|---|---|
| `No module named bpy` | `setup_blender.py --install`; wheels need a matching Python (4.5 uses 3.11) |
| normals point inward | reverse face or profile order; `from_bmesh` recalculates for closed meshes |
| non-manifold edges | merge doubles, close caps, simplify the boolean |
| boolean does nothing or breaks | make sure both meshes are watertight; avoid coplanar faces |
| black patches after bake | overlapping UVs or zero-area faces; raise island margin |
| bake too slow | lower `--texture`, share materials, use flat materials for small parts |
| render too slow | `--size 360 --samples 8 --modes color` |
| textures missing in FBX viewer | use GLB, or re-link the embedded images |
| model tiny or huge | check units; STL is in millimetres |
| command times out | run pipeline steps one at a time |
