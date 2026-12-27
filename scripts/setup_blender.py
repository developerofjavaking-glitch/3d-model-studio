"""Find Blender (binary or bpy module); with --install, fetch bpy. Usage: python setup_blender.py [--install]"""
import os
import shutil
import subprocess
import sys


def has_bpy(python):
    return subprocess.run([python, '-c', 'import bpy'], capture_output=True).returncode == 0


def main():
    venv = os.path.expanduser('~/.studio-bpy')
    venv_py = os.path.join(venv, 'Scripts' if os.name == 'nt' else 'bin', 'python')
    if has_bpy(sys.executable):
        return print('READY python:', sys.executable)
    if os.path.exists(venv_py) and has_bpy(venv_py):
        return print('READY python:', venv_py)
    if shutil.which('blender'):
        return print('READY blender:', shutil.which('blender'))
    if '--install' not in sys.argv:
        sys.exit('NOT FOUND. Run again with --install, or install Blender from blender.org.')
    # bpy wheels exist only for specific Python versions, so build a matching venv with uv.
    if not shutil.which('uv'):
        cmd = [sys.executable, '-m', 'pip', 'install', 'uv']
        if subprocess.run(cmd).returncode:
            subprocess.run(cmd + ['--break-system-packages'], check=True)
    uv = shutil.which('uv') or os.path.join(os.path.dirname(sys.executable), 'uv')
    subprocess.run([uv, 'venv', '-p', '3.11', venv], check=True)
    subprocess.run([uv, 'pip', 'install', '-p', venv_py, 'bpy==4.5.*'], check=True)
    print('READY python:', venv_py)


if __name__ == '__main__':
    main()
