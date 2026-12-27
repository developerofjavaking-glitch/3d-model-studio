"""Copy to your work folder as build.py and replace the parts. Run through pipeline.py."""
from studio import *

# Every size is a named constant in metres. Front faces -Y, ground is z = 0.
WIDTH, DEPTH, HEIGHT = 1.0, 0.6, 0.5


def body(paint):
    box('body', (WIDTH, DEPTH, HEIGHT), (0, 0, HEIGHT / 2), paint, bev=0.03, segments=3)


def build():
    paint = preset('car_paint')
    body(paint)            # one function per row of the part table in plan.md


reset()
build()
save(argv()[0] if argv() else 'model.blend')
