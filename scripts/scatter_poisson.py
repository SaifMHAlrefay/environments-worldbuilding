#!/usr/bin/env python3
"""Poisson-disk scatter: evenly-natural points with a minimum spacing, dropped onto a terrain by
ray cast, then linked-duplicate instances with random rotation and scale.

In Blender:  ns = {}; exec(open(PATH).read(), ns)
             ns["scatter"]("Terrain", ["Palm_A", "Palm_B"], area=(200, 200), min_dist=8, seed=3)
Check:       python scatter_poisson.py --selftest
"""
import math
import random
import sys

try:
    import bpy
    from mathutils import Vector
except ImportError:
    bpy = None


def poisson_disk(width, height, r, seed=0, k=30):
    """Bridson's algorithm. Returns points in [0,width)x[0,height) at least r apart."""
    rng = random.Random(seed)
    cell = r / math.sqrt(2)
    gw, gh = int(math.ceil(width / cell)), int(math.ceil(height / cell))
    grid = [[None] * gh for _ in range(gw)]
    pts, active = [], []

    def put(p):
        pts.append(p)
        active.append(p)
        grid[int(p[0] / cell)][int(p[1] / cell)] = p

    put((rng.uniform(0, width), rng.uniform(0, height)))
    while active:
        i = rng.randrange(len(active))
        base = active[i]
        for _ in range(k):
            a, d = rng.uniform(0, 2 * math.pi), rng.uniform(r, 2 * r)
            p = (base[0] + d * math.cos(a), base[1] + d * math.sin(a))
            if not (0 <= p[0] < width and 0 <= p[1] < height):
                continue
            gx, gy = int(p[0] / cell), int(p[1] / cell)
            ok = True
            for ix in range(max(0, gx - 2), min(gw, gx + 3)):
                for iy in range(max(0, gy - 2), min(gh, gy + 3)):
                    q = grid[ix][iy]
                    if q and (q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2 < r * r:
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                put(p)
                break
        else:
            active.pop(i)
    return pts


def scatter(terrain, sources, area=(100, 100), min_dist=5.0, seed=0, scale_range=(0.8, 1.2), max_tilt_deg=4):
    if bpy is None:
        raise RuntimeError("run inside Blender")
    sc = bpy.context.scene
    dg = bpy.context.evaluated_depsgraph_get()
    rng = random.Random(seed)
    col = bpy.data.collections.new(f"Scatter_{terrain}")
    sc.collection.children.link(col)
    srcs = [bpy.data.objects[s] for s in sources]
    placed = 0
    for x, y in poisson_disk(area[0], area[1], min_dist, seed):
        origin = Vector((x - area[0] / 2, y - area[1] / 2, 10_000))
        hit, loc, nrm, _, ob, _ = sc.ray_cast(dg, origin, Vector((0, 0, -1)))
        if not hit or ob.name != terrain:
            continue
        src = rng.choice(srcs)
        inst = bpy.data.objects.new(f"{src.name}_inst", src.data)
        col.objects.link(inst)
        inst.location = loc
        t = math.radians(max_tilt_deg)
        inst.rotation_euler = (rng.uniform(-t, t), rng.uniform(-t, t), rng.uniform(0, 2 * math.pi))
        s = rng.uniform(*scale_range)
        inst.scale = (s, s, s)
        placed += 1
    return {"collection": col.name, "instances": placed}


def selftest():
    pts = poisson_disk(50, 50, 5, seed=1)
    md = min(math.dist(a, b) for i, a in enumerate(pts) for b in pts[i + 1:])
    assert md >= 5 - 1e-9 and len(pts) > 40, (md, len(pts))
    if bpy is None:
        print(f"selftest ok: {len(pts)} points, min spacing {md:.2f} >= 5 (pure; Blender checks skipped)")
        return
    import bmesh
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    me = bpy.data.meshes.new("Terrain")
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=4, y_segments=4, size=30)
    bmesh.ops.translate(bm, vec=(0, 0, 2.0), verts=bm.verts)
    bm.to_mesh(me)
    sc.collection.objects.link(bpy.data.objects.new("Terrain", me))
    rock = bpy.data.meshes.new("rock")
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=0.5); bm.to_mesh(rock)
    sc.collection.objects.link(bpy.data.objects.new("Rock", rock))
    r = scatter("Terrain", ["Rock"], area=(60, 60), min_dist=6, seed=2)
    zs = [o.location.z for o in bpy.data.collections[r["collection"]].objects]
    assert r["instances"] > 10 and all(abs(z - 2.0) < 1e-4 for z in zs), r
    print(f"selftest ok: Poisson spacing holds; {r['instances']} rocks dropped onto terrain at z=2 — blender ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
