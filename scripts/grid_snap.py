#!/usr/bin/env python3
"""Snap modular-kit objects to a grid (location and 90-degree yaw) and report off-grid pieces.

In Blender:  ns = {}; exec(open(PATH).read(), ns)
             ns["grid_report"](collection="Kit", grid=1.0)       # report only
             ns["grid_snap"](collection="Kit", grid=1.0)         # snap (save a version first)
Check:       python grid_snap.py --selftest
"""
import math
import sys

try:
    import bpy
except ImportError:
    bpy = None


def snap_value(v, grid):
    return round(v / grid) * grid


def snap_yaw(rad, step_deg=90):
    step = math.radians(step_deg)
    return round(rad / step) * step


def off_grid(loc, grid, tol=1e-3):
    return any(abs(v - snap_value(v, grid)) > tol for v in loc)


def _objs(collection):
    col = bpy.data.collections[collection] if collection else bpy.context.scene.collection
    return [o for o in col.all_objects if o.type in {"MESH", "EMPTY"}]


def grid_report(collection=None, grid=1.0):
    if bpy is None:
        raise RuntimeError("run inside Blender")
    bad = [o.name for o in _objs(collection) if off_grid(o.location, grid)]
    return {"checked": len(_objs(collection)), "off_grid": bad}


def grid_snap(collection=None, grid=1.0, yaw_step=90):
    if bpy is None:
        raise RuntimeError("run inside Blender")
    moved = 0
    for o in _objs(collection):
        new = [snap_value(v, grid) for v in o.location]
        yaw = snap_yaw(o.rotation_euler.z, yaw_step)
        if off_grid(o.location, grid) or abs(yaw - o.rotation_euler.z) > 1e-5:
            o.location = new
            o.rotation_euler.z = yaw
            moved += 1
    return {"snapped": moved}


def selftest():
    assert snap_value(1.26, 0.5) == 1.5 and abs(snap_yaw(math.radians(93)) - math.pi / 2) < 1e-9
    assert off_grid((1.0, 2.01, 0), 1.0) and not off_grid((1.0, 2.0, 0), 1.0)
    if bpy is None:
        print("selftest ok (pure checks; Blender checks skipped)")
        return
    bpy.ops.wm.read_factory_settings(use_empty=False)
    cube = bpy.data.objects["Cube"]
    cube.location = (1.04, 1.97, 0.0)
    cube.rotation_euler.z = math.radians(88)
    assert grid_report(grid=1.0)["off_grid"]
    grid_snap(grid=1.0)
    assert tuple(cube.location) == (1.0, 2.0, 0.0) and abs(math.degrees(cube.rotation_euler.z) - 90) < 1e-3
    print("selftest ok: off-grid cube reported, snapped to (1,2,0) and 90 deg — blender ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
