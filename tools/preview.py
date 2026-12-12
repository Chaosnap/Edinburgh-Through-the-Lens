"""Low-sample Cycles proof of one of the 14 print views. Never saves the project."""
from pathlib import Path
import sys

import bpy

view = sys.argv[sys.argv.index("--") + 1]
scene = next(s for s in bpy.data.scenes if s.name.startswith(view + " "))
bpy.context.window.scene = scene
prefs = bpy.context.preferences.addons["cycles"].preferences
scene.cycles.device = "CPU"
for backend in ("OPTIX", "CUDA", "HIP", "METAL", "ONEAPI"):
    try:
        prefs.compute_device_type = backend
        prefs.get_devices()
    except (TypeError, RuntimeError):
        continue
    if any(device.type == backend for device in prefs.devices):
        for device in prefs.devices:
            device.use = device.type == backend
        scene.cycles.device = "GPU"
        break
scene.cycles.denoising_use_gpu = False
scene.cycles.samples = 6
scene.cycles.adaptive_min_samples = 2
scene.render.resolution_percentage = 25
scene.render.image_settings.color_depth = "8"
scene.render.filepath = str(Path(__file__).resolve().parents[1] / "iterations" / f"proof-{view}.png")
bpy.ops.render.render(write_still=True, scene=scene.name)
