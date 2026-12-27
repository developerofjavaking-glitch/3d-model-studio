# Choosing a format

| format | best for | materials | rig and animation | notes |
|---|---|---|---|---|
| GLB | web, AR, Android, Godot, previews | PBR, embedded | yes | safest default, one file |
| glTF | web development | PBR, separate textures | yes | folder with .bin and images |
| FBX | Unity, Unreal, Maya, Max | basic, textures embedded | yes | check material links after import |
| OBJ | old tools, exchange | .mtl, basic PBR | no | send the .mtl and textures too |
| STL | 3D printing | none | no | exported in millimetres |
| PLY | scanning, research | none here | no | geometry only |
| USDZ | iPhone and iPad AR, Vision Pro | PBR | limited | test on the device |
| BLEND | further editing in Blender | everything | yes | baked maps linked, original nodes kept |

`--formats all` writes every format in this table.

Questions that settle it: Where will you open it? Does it move? Will you print it?

Not produced by these scripts: .max, .ma/.mb, .c4d, .skp, .step, .iges. Offer FBX, OBJ or GLB,
which those tools import. CAD formats need a CAD kernel, not a mesh tool.

## Engine notes
- Unity: FBX (scale is set for units) or GLB with a glTF importer. Re-check glass and emission.
- Unreal: FBX or GLB. Enable skeletal mesh import for rigged files.
- Web (three.js): GLB with GLTFLoader.
- Printing: needs watertight, joined solids, walls of at least 1.2 mm (FDM). Parts that only overlap
  must be unioned (`boolean(a, b, 'UNION')`) or checked in the slicer.
