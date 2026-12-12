"""Build both editable Blender projects from local, metric geometry."""
import argparse
import concurrent.futures
import os
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
PARTS = """street flights closes civic bronze cross west devil mile bridge kirk station
cockburn traffic paving service rainbed streetlife walkers terrace garden ward ends
uppermile princes highcast parliament eastsky""".split()
PROJECTS = {"prints": "Waverley Bridge - Prints", "reel": "The Flowers of Edinburgh - Camera Reel"}
EXTRA = {"prints": "printroom.py", "reel": "timeline.py"}
ENV = {**os.environ, "PYTHONUTF8": "1", "OPENBLAS_NUM_THREADS": "1", "OMP_NUM_THREADS": "1"}


def run(*args):
    print("+", *args, flush=True)
    subprocess.run(args, cwd=ROOT, env=ENV, check=True)


def part(name):
    script = "earthworks" if name == "street" else name
    flags = ["--detail"] if name == "street" else []
    run(sys.executable, "src/" + script + ".py", *flags)
    if not (ROOT / "cache" / (name + ".bin")).is_file():
        raise SystemExit(f"Missing geometry for {name}")


def prepare(jobs):
    # The first pass writes the shared map/grade caches and lays down the mesh
    # that the bridge markings conform to. Other districts can then run in parallel.
    part("street")
    with concurrent.futures.ThreadPoolExecutor(max_workers=jobs) as pool:
        list(pool.map(part, PARTS[1:]))
    for zone in "closes civic cross market mile cockburn kirk".split():
        if not (ROOT / "cache" / (zone + "-weather.png")).is_file():
            raise SystemExit(f"Missing weather atlas for {zone}")
    run(sys.executable, "src/weather.py")
    run(sys.executable, "src/blocking.py")


def blender(*args):
    program = os.getenv("BLENDER") or shutil.which("blender")
    if not program:
        raise SystemExit("Set BLENDER to the Blender 5.2 executable.")
    run(program, "-b", "--factory-startup", "--disable-autoexec", *args)


def build(kind):
    dest = ROOT / (PROJECTS[kind] + ".blend")
    if dest.exists():
        raise SystemExit(f"Preserved existing project. Move or rename it first: {dest}")
    if not all((ROOT / "cache" / (k + ".bin")).is_file() for k in PARTS):
        raise SystemExit("Run python tools/build.py prepare first.")
    run(sys.executable, "tools/assets.py", "check")
    blender("--python-exit-code", "5", "-P", "src/blend.py", "--",
            "--preset", "look", "--parts", ",".join(PARTS), "--views", "none",
            "--cameras", "albumcam.py", "--extra", EXTRA[kind],
            "--pack", "--bevel", "--save", PROJECTS[kind])


def check(kind):
    blender(ROOT / (PROJECTS[kind] + ".blend"), "--python-exit-code", "5",
            "-P", "src/verify.py")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("step", choices=["prepare", "prints", "reel", "check", "preview"])
    parser.add_argument("--jobs", type=int, choices=range(1, 9), default=3)
    parser.add_argument("--project", choices=PROJECTS, default="prints", help="Project to check")
    parser.add_argument("--view", default="01", choices=[f"{n:02}" for n in range(1, 15)])
    args = parser.parse_args()
    for name in ("cache", "plates", "iterations", "logs"):
        (ROOT / name).mkdir(exist_ok=True)
    if args.step == "prepare":
        prepare(args.jobs)
    elif args.step == "check":
        check(args.project)
    elif args.step == "preview":
        blender(ROOT / (PROJECTS["prints"] + ".blend"), "--python-exit-code", "5",
                "-P", "tools/preview.py", "--", args.view)
    else:
        build(args.step)
        check(args.step)


if __name__ == "__main__":
    main()
