#!/usr/bin/env python3
"""Seeded blockout city: a grid of blocks split into plots, each with a building whose height
follows style rules. Fast to regenerate; meant for layout and composition, not final art.

In Blender:  ns = {}; exec(open(PATH).read(), ns)
             ns["city_blocks"](blocks_x=6, blocks_y=6, style="gulf", seed=7)
Styles: gulf (tower corridor along x=0), gothic (dense 4-7 storeys + spires), generic.
Check:  python city_blocks.py --selftest
"""
import math
import random
import sys

try:
    import bpy
    import bmesh
except ImportError:
    bpy = None

STYLES = {
    "gulf": dict(block=90.0, road=24.0, plots=2, floor=3.6, setback=6.0),
    "gothic": dict(block=40.0, road=7.0, plots=4, floor=3.3, setback=0.5),
    "generic": dict(block=60.0, road=12.0, plots=3, floor=3.3, setback=3.0),
}


def floors_for(style, x, y, rng, extent):
    if style == "gulf":
        d = abs(x) / max(extent, 1)                      # distance from the corridor spine
        if d < 0.25:
            return rng.randint(35, 90)                    # towers on the spine
        if d < 0.5:
            return rng.randint(10, 30)
        return rng.randint(2, 6)                           # villas / low-rise behind
    if style == "gothic":
        return rng.randint(4, 7)
    return max(1, int(rng.gauss(8, 4)))


def plan(blocks_x, blocks_y, style="generic", seed=1):
    s = STYLES[style]
    rng = random.Random(seed)
    pitch = s["block"] + s["road"]
    ox, oy = -(blocks_x - 1) * pitch / 2, -(blocks_y - 1) * pitch / 2
    extent = blocks_x * pitch / 2
    out = []
    for bx in range(blocks_x):
        for by in range(blocks_y):
            cx, cy = ox + bx * pitch, oy + by * pitch
            n = s["plots"]
            plot = s["block"] / n
            for px in range(n):
                for py in range(n):
                    x = cx - s["block"] / 2 + plot * (px + 0.5)
                    y = cy - s["block"] / 2 + plot * (py + 0.5)
                    fl = floors_for(style, x, y, rng, extent)
                    w = max(4.0, plot - 2 * s["setback"]) * rng.uniform(0.75, 1.0)
                    d = max(4.0, plot - 2 * s["setback"]) * rng.uniform(0.75, 1.0)
                    spire = style == "gothic" and rng.random() < 0.04
                    out.append(dict(x=x, y=y, w=w, d=d, h=fl * s["floor"], floors=fl, spire=spire))
    return out


def city_blocks(blocks_x=5, blocks_y=5, style="generic", seed=1, name="City"):
    if bpy is None:
        raise RuntimeError("run inside Blender")
    old = bpy.data.collections.get(f"{name}_{style}")
    if old:
        for ob in list(old.objects):
            me = ob.data
            bpy.data.objects.remove(ob)
            if me and me.users == 0:
                bpy.data.meshes.remove(me)
        col = old
    else:
        col = bpy.data.collections.new(f"{name}_{style}")
        bpy.context.scene.collection.children.link(col)
    buildings = plan(blocks_x, blocks_y, style, seed)
    bm = bmesh.new()
    for b in buildings:
        r = bmesh.ops.create_cube(bm, size=1.0)
        vs = r["verts"]
        bmesh.ops.scale(bm, vec=(b["w"], b["d"], b["h"]), verts=vs)
        bmesh.ops.translate(bm, vec=(b["x"], b["y"], b["h"] / 2), verts=vs)
        if b["spire"]:
            c = bmesh.ops.create_cone(bm, segments=8, radius1=b["w"] * 0.3, radius2=0, depth=b["h"] * 0.8)
            bmesh.ops.translate(bm, vec=(b["x"], b["y"], b["h"] + b["h"] * 0.4), verts=c["verts"])
    me = bpy.data.meshes.new(f"{name}_{style}_blockout")
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(f"{name}_{style}_blockout", me)
    col.objects.link(ob)
    ground = bpy.data.meshes.new(f"{name}_ground")
    s = STYLES[style]
    size = max(blocks_x, blocks_y) * (s["block"] + s["road"]) + s["road"]
    gb = bmesh.new()
    bmesh.ops.create_grid(gb, x_segments=1, y_segments=1, size=size / 2)
    gb.to_mesh(ground)
    gb.free()
    col.objects.link(bpy.data.objects.new(f"{name}_ground", ground))
    hs = [b["h"] for b in buildings]
    return {"collection": col.name, "buildings": len(buildings), "max_height_m": round(max(hs), 1),
            "mean_height_m": round(sum(hs) / len(hs), 1), "spires": sum(b["spire"] for b in buildings)}


def selftest():
    a, b = plan(4, 4, "gulf", 7), plan(4, 4, "gulf", 7)
    assert a == b and len(a) == 4 * 4 * 4
    spine = [x for x in a if abs(x["x"]) < 60]
    edge = [x for x in a if abs(x["x"]) > 120]
    assert sum(x["h"] for x in spine) / len(spine) > 3 * sum(x["h"] for x in edge) / len(edge)
    g = plan(3, 3, "gothic", 2)
    assert all(4 * 3.3 <= x["h"] <= 7 * 3.3 for x in g)
    if bpy is None:
        print("selftest ok (pure checks; Blender checks skipped)")
        return
    bpy.ops.wm.read_factory_settings(use_empty=True)
    r = city_blocks(4, 4, "gulf", 7)
    r = city_blocks(4, 4, "gulf", 7)       # regenerating replaces, not duplicates
    col = bpy.data.collections[r["collection"]]
    assert len(col.objects) == 2 and r["buildings"] == 64, r
    print(f"selftest ok: 64 buildings, max {r['max_height_m']} m, towers on the spine; rerun replaces — blender ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
