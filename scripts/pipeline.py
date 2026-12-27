"""One command: build -> check -> render -> bake -> export -> verify.

  python pipeline.py build.py --formats glb,fbx,png --name chair --out work/
--formats is required on purpose: ask the user which files they need first.
Works with the bpy module (this python) or a `blender` binary.
"""
import argparse
import os
import shutil
import subprocess
import sys

from deliver import MODEL, deliver, parse  # same folder

HERE = os.path.dirname(os.path.abspath(__file__))


def runner():
    if subprocess.run([sys.executable, '-c', 'import bpy'], capture_output=True).returncode == 0:
        return lambda script, *a: [sys.executable, os.path.join(HERE, script), '--', *a]
    exe = os.environ.get('BLENDER') or shutil.which('blender')
    if not exe:
        sys.exit('Blender not found. Run: python setup_blender.py --install')
    return lambda script, *a: [exe, '-b', '--factory-startup', '--python-exit-code', '1',
                               '--python', os.path.join(HERE, script), '--', *a]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('build')
    ap.add_argument('--formats', required=True)
    ap.add_argument('--out', default='work')
    ap.add_argument('--budget', type=int, default=0)
    ap.add_argument('--texture', type=int, default=1024)
    ap.add_argument('--render-size', type=int, default=512)
    ap.add_argument('--samples', type=int, default=16)
    ap.add_argument('--no-render', action='store_true')
    ap.add_argument('--name', default='model')
    a = ap.parse_args()
    wanted = parse(a.formats)          # fail on a typo before spending time building
    models = ','.join(f for f in wanted if f in MODEL) or 'glb'
    if a.no_render and 'png' in wanted:
        sys.exit('png was requested, so --no-render cannot be used')

    out = os.path.abspath(a.out)
    os.makedirs(out, exist_ok=True)
    p = lambda n: os.path.join(out, n)
    cmd = runner()

    def step(name, script, *args):
        print(f'=== {name}', flush=True)
        r = subprocess.run(cmd(script, *args), capture_output=True, text=True)
        keep = ('TRIANGLES', 'ERROR', 'WARN', 'NO ', 'saved', 'exported', 'baked', 'sheet', 'model.', 'PAUSED', 'DELIVER')
        for line in r.stdout.splitlines():
            if line.startswith(keep):
                print(line)
        if r.returncode == 3:
            sys.exit(f'PAUSED in {name}. Continue with: python turntable.py -- {args[0]} {args[1]} '
                     f'(repeat until saved), then: python deliver.py {out} --formats {a.formats} --name {a.name}')
        if r.returncode:
            print(r.stdout[-3000:], r.stderr[-3000:], sep='\n')
            sys.exit(f'FAILED at {name}')

    if os.path.exists(p('export')):
        shutil.rmtree(p('export'))
    step('build', 'run.py', os.path.abspath(a.build), p('model.blend'))
    step('check', 'check_model.py', p('model.blend'), '--budget', str(a.budget),
         '--json', p('report.json'))
    if not a.no_render:
        step('render', 'render_views.py', p('model.blend'), p('renders'),
             '--size', str(a.render_size), '--samples', str(a.samples))
    step('bake', 'bake_textures.py', p('model.blend'), p('baked.blend'), str(a.texture))
    step('export', 'export_all.py', p('baked.blend'), p('export'), models)
    step('verify', 'verify.py', p('export'))
    if 'mp4' in wanted:
        step('turntable', 'turntable.py', p('baked.blend'), p('turntable.mp4'))
    deliver(out, a.formats, a.name)
    print('DONE ->', p('deliver'))


if __name__ == '__main__':
    main()
