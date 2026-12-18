#!/usr/bin/env python3
"""Terrain at real size from a heightmap image (16-bit PNG/EXR preferred) or procedural noise.
Non-destructive: subdivided grid + Displace modifier (the image or a Blender noise texture).

In Blender:  ns = {}; exec(open(PATH).read(), ns)
             ns["terrain"](size_m=2000, max_height_m=120, heightmap=r"C:/maps/dem_16bit.png")
             ns["terrain"](size_m=500, max_height_m=25, noise_scale=0.4)      # procedural dunes/hills
Check:       python heightmap_terrain.py --selftest
"""
import sys

try:
    import bpy
    import bmesh
except ImportError:
    bpy = None


def resolution_for(size_m, metres_per_vertex):
    """Grid subdivisions for a target vertex spacing (capped for viewport sanity)."""
    return max(2, min(1024, int(round(size_m / metres_per_vertex))))


def terrain(size_m=500.0, max_height_m=30.0, heightmap=None, metres_per_vertex=2.0, noise_scale=0.5,
            name="Terrain"):
    if bpy is None:
        raise RuntimeError("run inside Blender")
    n = resolution_for(size_m, metres_per_vertex)
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=n, y_segments=n, size=size_m / 2)
    bm.to_mesh(me)
    bm.free()
    uv = me.uv_layers.new(name="UVMap")
    for poly in me.polygons:
        for li in poly.loop_indices:
            co = me.vertices[me.loops[li].vertex_index].co
            uv.data[li].uv = (co.x / size_m + 0.5, co.y / size_m + 0.5)
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    if heightmap:
        tex = bpy.data.textures.new(f"{name}_height", "IMAGE")
        tex.image = bpy.data.images.load(heightmap)
        tex.image.colorspace_settings.name = "Non-Color"
        tex.extension = "EXTEND"
    else:
        tex = bpy.data.textures.new(f"{name}_noise", "CLOUDS")
        tex.noise_scale = noise_scale
        tex.noise_depth = 4
    mod = ob.modifiers.new("Height", "DISPLACE")
    mod.texture = tex
    mod.texture_coords = "UV"
    mod.strength = max_height_m
    mod.mid_level = 0.0
    return {"object": ob.name, "grid": n, "vertices": len(me.vertices), "size_m": size_m,
            "max_height_m": max_height_m, "source": heightmap or "procedural clouds noise"}


def selftest():
    assert resolution_for(2000, 2) == 1000 and resolution_for(10, 50) == 2 and resolution_for(10**6, 1) == 1024
    if bpy is None:
        print("selftest ok (pure checks; Blender checks skipped)")
        return
    import os
    import tempfile
    bpy.ops.wm.read_factory_settings(use_empty=True)
    img = bpy.data.images.new("hm", 16, 16, float_buffer=True)
    px = []
    for y in range(16):
        for x in range(16):
            v = x / 15.0
            px += [v, v, v, 1.0]
    img.pixels = px
    path = os.path.join(tempfile.mkdtemp(), "hm.exr")
    img.filepath_raw, img.file_format = path, "OPEN_EXR"
    img.save()
    r = terrain(size_m=100, max_height_m=10, heightmap=path, metres_per_vertex=5)
    ob = bpy.data.objects[r["object"]]
    dg = bpy.context.evaluated_depsgraph_get()
    me = ob.evaluated_get(dg).to_mesh()
    zs = [v.co.z for v in me.vertices]
    assert max(zs) > 8 and min(zs) < 1, (min(zs), max(zs))
    print(f"selftest ok: {r['vertices']} verts, ramp heightmap displaces 0..{max(zs):.1f} m — blender ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
