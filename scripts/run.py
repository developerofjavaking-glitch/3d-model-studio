"""Run a build script with the studio library importable. Usage: run.py build.py out.blend [args]"""
import os
import runpy
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from studio.core import argv  # noqa: E402

args = argv()
build = os.path.abspath(args[0])
sys.argv = [build, '--'] + args[1:]
runpy.run_path(build, run_name='__main__')
