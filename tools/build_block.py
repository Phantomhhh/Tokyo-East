# SPDX-License-Identifier: MIT
"""Build a small editable massing study from TOKYO EAST Data in Blender.
Run in a new background process. This is a stand-alone example, not a city installer.
"""
import argparse
import json
import math
import sys
from pathlib import Path

import bpy
from mathutils import Vector


def prism_source(outline, height, center):
    """Build side quads and two n-gons in object-local metres with outward normals."""
    pts = []
    for x, y in outline:
        pt = (x - center[0], y - center[1])
        if not pts or pts[-1] != pt:
            pts.append(pt)
    if pts and pts[0] == pts[-1]:
        pts.pop()
    n = len(pts)
    area2 = sum(x * pts[(j+1) % n][1] - y * pts[(j+1) % n][0]
                for j, (x, y) in enumerate(pts))
    if n < 3 or len(set(pts)) != n or abs(area2) < 0.02 or height <= 0:
        return None
    if area2 < 0:
        pts.reverse()
    verts = [(x, y, z) for z in (0, height) for x, y in pts]
    sides = [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)]
    return verts, [tuple(reversed(range(n))), tuple(range(n, 2*n))] + sides


def make_material(name, rgb):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*rgb, 1)
    mat.roughness = 0.78
    return mat


def build(data, output, center, radius):
    if not bpy.app.background or bpy.data.filepath:
        raise RuntimeError("Use a fresh Blender background process without an input file.")
    if output.exists() or output.suffix.lower() != ".blend":
        raise ValueError("Choose a new .blend path")
    if not 5 <= radius <= 500:
        raise ValueError("Choose a radius between 5 and 500 metres.")
    footprints = json.loads((data / "footprints.json").read_bytes())
    routes = json.loads((data / "routes.json").read_bytes())
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.name = "TOKYO EAST | Block study"
    scene.unit_settings.system = "METRIC"
    scene["credits"] = "Adapted PLATEAU FY2025 / © OpenStreetMap contributors, ODbL 1.0. Keep LEGAL."
    scene["center_m"] = list(center)
    scene["radius_m"] = radius
    scene.render.filepath = "//renders/"
    shells = bpy.data.collections.new("Footprints | local plane")
    scene.collection.children.link(shells)
    walls = make_material("Clay", (0.69, 0.65, 0.58))
    roof = make_material("Graphite", (0.26, 0.29, 0.33))
    count = 0
    for i, rec in enumerate(footprints):
        anchor = (rec["x"], rec["y"])
        if math.dist(anchor, center) > radius:
            continue
        geom = prism_source(rec["p"], rec["h"], anchor)
        if not geom:
            continue
        mesh = bpy.data.meshes.new(f"Block {i:05}")
        mesh.from_pydata(geom[0], [], geom[1])
        mesh.validate()
        mesh.update()
        mesh.materials.append(walls)
        mesh.materials.append(roof)
        if len(mesh.polygons) > 1:
            mesh.polygons[1].material_index = 1
        obj = bpy.data.objects.new(mesh.name, mesh)
        obj.location = (*anchor, 0)
        obj["source_id"] = rec["uid"]
        obj["row_index"] = i
        obj["height_m"] = rec["h"]
        shells.objects.link(obj)
        count += 1
    if count == 0:
        raise ValueError("No usable footprints selected. Check center and radius in scene metres.")
    # Split the guide whenever a branch leaves the cutout so there are no false chords.
    guide = bpy.data.curves.new("Walks | XY only", "CURVE")
    guide.dimensions = "3D"
    guide.bevel_depth = 0.47
    guide.materials.append(make_material("Persimmon", (0.9, 0.12, 0.03)))
    for path in routes.values():
        run = []
        for sample in path + [None]:
            if sample and math.dist(sample[1:3], center) <= radius:
                run.append(sample[1:3])
                continue
            if len(run) >= 2:
                spline = guide.splines.new("POLY")
                spline.points.add(len(run)-1)
                for point, xy in zip(spline.points, run):
                    point.co = (*xy, 0.65, 1)
            run = []
    if guide.splines:
        scene.collection.objects.link(bpy.data.objects.new(guide.name, guide))
    cam = bpy.data.cameras.new("Axonometric")
    cam.type = "ORTHO"
    cam.ortho_scale = radius * 3.3
    cam.clip_end = 10000
    scene.camera = bpy.data.objects.new(cam.name, cam)
    scene.collection.objects.link(scene.camera)
    aim = Vector((*center, 0))
    scene.camera.location = aim + Vector((radius, -radius, max(100, radius * 1.6)))
    scene.camera.rotation_euler = (aim-scene.camera.location).to_track_quat("-Z", "Y").to_euler()
    scene.render.engine = "CYCLES"
    scene.render.resolution_x = 960
    scene.render.resolution_y = 740
    scene.render.resolution_percentage = 100
    scene.cycles.samples = 8
    scene.world = bpy.data.worlds.new("Ambient")
    scene.world.color = (0.5, 0.58, 0.7)
    sun = bpy.data.lights.new("Key", "SUN")
    sun.energy = 3.2
    light = bpy.data.objects.new(sun.name, sun)
    light.rotation_euler = (0.6, 0.4, -0.2)
    scene.collection.objects.link(light)
    output.parent.mkdir(exist_ok=True, parents=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(output), compress=True, check_existing=True)
    print(f"TOKYO EAST • {count} independent buildings and {len(guide.splines)} route segments")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--data", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--center", type=float, nargs=2, default=(1597, 689))
    ap.add_argument("--radius", type=float, default=125)
    args = ap.parse_args(sys.argv[sys.argv.index("--")+1:])
    build(args.data.resolve(), args.out.resolve(), tuple(args.center), args.radius)

