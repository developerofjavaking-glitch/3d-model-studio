"""Collect exactly the files the user asked for.

  python deliver.py work --formats glb,obj,png --name tin_house
Single-file formats are copied as name.ext; obj and gltf are zipped with their side files.
"""
import argparse
import os
import shutil
import sys
import zipfile

SINGLE = ('glb', 'fbx', 'stl', 'ply', 'usdz', 'blend')
MODEL = SINGLE + ('obj', 'gltf')
EXTRA = ('png', 'mp4')


def parse(text):
    wanted = [f.strip().lower().lstrip('.') for f in text.split(',') if f.strip()]
    if 'all' in wanted:
        wanted = list(MODEL) + [f for f in wanted if f in EXTRA]
    bad = [f for f in wanted if f not in MODEL + EXTRA]
    if bad or not wanted:
        sys.exit(f'unsupported format(s) {bad}; choose from all, {", ".join(MODEL + EXTRA)}')
    return list(dict.fromkeys(wanted))


def zip_files(path, root, files):
    with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as z:
        for f in files:
            z.write(f, os.path.relpath(f, root))


def deliver(work, formats, name='model'):
    export, out = os.path.join(work, 'export'), os.path.join(work, 'deliver')
    shutil.rmtree(out, ignore_errors=True)
    os.makedirs(out)
    made = []
    for f in parse(formats):
        dst = os.path.join(out, f'{name}.{f}')
        if f in SINGLE:
            shutil.copy(os.path.join(export, f'model.{f}'), dst)
        elif f == 'png':
            shutil.copy(os.path.join(work, 'renders', 'hero.png'), dst)
        elif f == 'mp4':
            shutil.copy(os.path.join(work, 'turntable.mp4'), dst)
        else:
            dst = os.path.join(out, f'{name}_{f}.zip')
            if f == 'gltf':
                root = os.path.join(export, 'gltf')
                files = [os.path.join(r, n) for r, _, ns in os.walk(root) for n in ns]
            else:
                root = export
                files = [os.path.join(export, n) for n in ('model.obj', 'model.mtl')]
                with open(files[1], encoding='utf-8') as fh:
                    for line in fh:
                        if line.startswith(('map_', 'norm ', 'bump ')):
                            tex = os.path.join(export, line.split()[-1])
                            if os.path.isfile(tex) and tex not in files:
                                files.append(tex)
            zip_files(dst, root, files)
        made.append(dst)
    for path in made:
        print(f'DELIVER {path} ({os.path.getsize(path)} bytes)')
    return made


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('work')
    ap.add_argument('--formats', required=True)
    ap.add_argument('--name', default='model')
    a = ap.parse_args()
    deliver(a.work, a.formats, a.name)
