#!/usr/bin/env python3
"""Generate napoleon/scenes/NN/ HyperFrames projects from scene definitions + plan.json (frame-exact)."""
import json, sys, os, pathlib, importlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
FPS = 30
t = json.loads((ROOT / "napoleon/script/timings.json").read_text())
starts = [round(s["start"] * FPS) for s in t["scenes"]]
total = round(t["total_seconds"] * FPS) if "total_seconds" in t else None
if total is None:
    total = starts[-1] + round(t["scenes"][-1]["duration"] * FPS)
ends = starts[1:] + [total]
plan = [{"id": s["id"], "start_frame": a, "frames": b - a, "start": a / FPS, "duration": (b - a) / FPS, "design_duration": 0} for s, a, b in zip(t["scenes"], starts, ends)]
dt = json.loads((ROOT / "napoleon/script/design_timings.json").read_text())
dstarts = [round(x["start"] * FPS) for x in dt["scenes"]]
dtotal = round(dt["total_seconds"] * FPS)
design = [(b - a) / FPS for a, b in zip(dstarts, dstarts[1:] + [dtotal])]
(ROOT / "napoleon/plan.json").write_text(json.dumps({"fps": FPS, "total_frames": total, "scenes": plan}, indent=1))
mods = [importlib.import_module(m) for m in ("scenes_a", "scenes_b", "scenes_c") if (ROOT / f"tools/{m}.py").exists()]
reg = {}
for m in mods: reg.update(m.SCENES)
only = [int(a) for a in sys.argv[1:]] or sorted(reg)
import studio
for i in only:
    p = plan[i - 1]
    dd = design[i - 1]
    kw = reg[i](dd)
    html = studio.build_scene(i, dd, k_speed=dd / p["duration"], **kw)
    d = ROOT / f"napoleon/scenes/{i:02d}"
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(html)
    import shutil
    for n in ("vendor",):
        l = d / n
        if l.is_symlink(): l.unlink()
        if not l.exists(): shutil.copytree(ROOT / "napoleon" / n, l)
    (d / "lib").mkdir(exist_ok=True)
    if (d / "lib").is_symlink(): (d / "lib").unlink(); (d / "lib").mkdir()
    shutil.copy(ROOT / "napoleon/lib/grain.png", d / "lib/grain.png")
    (d / "hyperframes.json").write_text((ROOT / "napoleon/hyperframes.json").read_text())
    (d / "meta.json").write_text(json.dumps({"id": f"scene-{i:02d}", "name": f"Scene {i}"}))
    print("scene", i, p["frames"], "frames", f"{len(html) // 1024} KB")
