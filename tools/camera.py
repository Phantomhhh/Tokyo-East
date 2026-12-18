# SPDX-License-Identifier: MIT
"""Add one editable snapshot from the CE camera register to a new copy of a scene."""
import argparse
import json
import sys
from pathlib import Path

import bpy
from mathutils import Matrix


def apply(data, key, out):
    if not bpy.app.background or not bpy.data.filepath:
        raise RuntimeError("Open a .blend in a new Blender background process.")
    if out.exists() or out.suffix.lower() != ".blend":
        raise ValueError("Use a fresh output .blend")
    if out.parent != Path(bpy.data.filepath).resolve().parent:
        raise ValueError("Save alongside the input to preserve its relative libraries.")
    d = json.loads((data / "cameras.json").read_bytes())[key]
    name = "Local • " + key
    lens = bpy.data.cameras.new(name)
    lens.lens = d["lens"]
    lens.sensor_fit, lens.sensor_width = d["sensor"]
    lens.shift_x, lens.shift_y = d["shift"]
    lens.clip_start, lens.clip_end = d["clip"]
    cam = bpy.data.objects.new(name, lens)
    scene = bpy.context.scene
    scene.collection.objects.link(cam)
    scene.frame_set(d["frame"])
    cam.matrix_world = Matrix(d["matrix"])
    scene.camera = cam
    bpy.ops.wm.save_as_mainfile(filepath=str(out), compress=True, relative_remap=False)
    print(f"Camera {key}, frame {scene.frame_current}, {lens.lens:g} mm")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, required=True)
    parser.add_argument("--key", default="F02")
    parser.add_argument("--out", type=Path, required=True)
    opts = parser.parse_args(sys.argv[sys.argv.index("--")+1:])
    apply(opts.data, opts.key, opts.out.resolve())

