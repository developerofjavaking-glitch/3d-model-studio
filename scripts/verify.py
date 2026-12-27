"""Verify exports: file structure, and with bpy a real re-import and triangle count.
Usage: -- outdir [--no-reimport]"""
import json
import os
import struct
import sys
import zipfile

EXTS = ('glb', 'gltf', 'fbx', 'obj', 'stl', 'ply', 'usdz', 'blend')


def structure(path, ext):
    size = os.path.getsize(path)
    if size == 0:
        return 'EMPTY'
    with open(path, 'rb') as f:
        head = f.read(84)
    if ext == 'glb':
        magic, ver, length = struct.unpack('<4sII', head[:12])
        return 'OK' if magic == b'glTF' and ver == 2 and length == size else 'BAD GLB'
    if ext == 'gltf':
        with open(path, encoding='utf-8') as f:
            d = json.load(f)
        miss = [x['uri'] for k in ('buffers', 'images') for x in d.get(k, [])
                if 'uri' in x and not x['uri'].startswith('data:')
                and not os.path.exists(os.path.join(os.path.dirname(path), x['uri']))]
        return f'MISSING {miss}' if miss else 'OK'
    if ext == 'stl':
        if len(head) == 84 and size == 84 + 50 * struct.unpack('<I', head[80:84])[0]:
            return 'OK'
        return 'OK' if head.startswith(b'solid') else 'BAD STL'
    if ext == 'obj' and not os.path.exists(path[:-4] + '.mtl'):
        return 'NO MTL'
    checks = {'usdz': zipfile.is_zipfile(path), 'fbx': head.startswith(b'Kaydara FBX Binary'),
              'ply': head.startswith(b'ply'), 'obj': True,
              'blend': head[:7] == b'BLENDER' or head[:4] == b'\x28\xb5\x2f\xfd'}
    return 'OK' if checks[ext] else f'BAD {ext.upper()}'


def reimport(path, ext):
    import bpy
    if ext == 'blend':
        bpy.ops.wm.open_mainfile(filepath=path)
    else:
        bpy.ops.wm.read_factory_settings(use_empty=True)
        op = {'glb': bpy.ops.import_scene.gltf, 'gltf': bpy.ops.import_scene.gltf,
              'fbx': bpy.ops.import_scene.fbx, 'obj': bpy.ops.wm.obj_import,
              'stl': bpy.ops.wm.stl_import, 'ply': bpy.ops.wm.ply_import,
              'usdz': bpy.ops.wm.usd_import}[ext]
        extra = {'disable_bone_shape': True} if ext in ('glb', 'gltf') else {}
        op(filepath=path, **extra)
    total = 0
    for o in bpy.context.scene.objects:
        if o.type == 'MESH':
            o.data.calc_loop_triangles()
            total += len(o.data.loop_triangles)
    return total, len(bpy.data.actions)


def main():
    a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    root = os.path.abspath(a[0])
    try:
        import bpy  # noqa: F401
        deep = '--no-reimport' not in a
    except ImportError:
        deep = False
    found, bad = 0, False
    for folder, _, files in os.walk(root):
        for name in sorted(files):
            ext = name.rsplit('.', 1)[-1].lower()
            if ext not in EXTS:
                continue
            path = os.path.join(folder, name)
            found += 1
            status, info = structure(path, ext), ''
            if status == 'OK' and deep:
                try:
                    tris, clips = reimport(path, ext)
                    info = f'{tris} tris, {clips} animation clip(s) after re-import'
                    status = 'OK' if tris else 'NO GEOMETRY'
                except Exception as exc:
                    status, info = 'IMPORT FAILED', str(exc)
            bad |= status != 'OK'
            print(f'{name:16} {status:8} {os.path.getsize(path):>10} bytes  {info}')
    if not found:
        print('NO MODEL FILES FOUND')
    sys.exit(1 if bad or not found else 0)


if __name__ == '__main__':
    main()
