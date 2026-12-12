"""Fetch missing Poly Haven inputs, or verify a local set without networking."""
import argparse
import hashlib
import http.client
import json
import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import re
import tempfile
import time
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "manifests" / "materials.json"
ORIGIN = "https://dl.polyhaven.org/file/ph-assets/"


def files():
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    seen = set()
    for asset in manifest["assets"]:
        for entry in asset["files"]:
            name = entry["path"]
            if (not re.fullmatch(r"materials/[a-z0-9_]+/\w+\.(jpg|hdr)", name)
                    or name.lower() in seen
                    or not entry["url"].startswith(ORIGIN)
                    or not re.fullmatch("[a-f0-9]{64}", entry["sha256"])
                    or not 0 < entry["size"] < 100_000_000):
                raise ValueError(f"Invalid material entry: {name}")
            seen.add(name.lower())
            yield entry
    if not seen:
        raise ValueError("Empty material manifest")


def matches(path, entry):
    if not path.is_file() or path.stat().st_size != entry["size"]:
        return False
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest() == entry["sha256"]


def download(path, entry):
    path.parent.mkdir(parents=True, exist_ok=True)
    req = Request(entry["url"], headers={
        "User-Agent": "Edinburgh-Through-the-Lens/1.0 (Blender scene builder)"
    })
    with tempfile.TemporaryDirectory(dir=path.parent) as scratch:
        part = Path(scratch) / "download"
        for attempt in range(3):
            try:
                with urlopen(req, timeout=60) as src, part.open("wb") as out:
                    if not src.geturl().startswith("https://"):
                        raise ValueError("Insecure redirect")
                    while block := src.read(256 * 1024):
                        if out.tell() + len(block) > entry["size"]:
                            raise ValueError("Unexpected download size")
                        out.write(block)
                if not matches(part, entry):
                    raise OSError("Incomplete file or SHA-256 mismatch")
                break
            except (OSError, http.client.HTTPException):
                if attempt == 2:
                    raise
                time.sleep(2 ** attempt)
        # Publish verified bytes atomically. Never replace a concurrent local edit.
        try:
            if os.name == "nt":
                os.rename(part, path)  # Windows refuses an existing destination.
            else:
                os.link(part, path)
        except FileExistsError:
            if not matches(path, entry):
                raise


def process(entry, fetch):
    name = entry["path"]
    path = ROOT / name
    try:
        if path.resolve() != path or path.is_symlink():
            raise ValueError("Redirected material path")
        if path.exists():
            if not matches(path, entry):
                raise ValueError("Modified file preserved. Move it aside before fetching.")
        elif fetch:
            download(path, entry)
            print(f"Fetched {name}", flush=True)
        else:
            raise FileNotFoundError("Missing")
    except (OSError, ValueError, http.client.HTTPException) as error:
        print(f"{name}: {error}", flush=True)
        return False
    return True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("fetch", "check"))
    args = parser.parse_args()
    entries = list(files())
    with ThreadPoolExecutor(max_workers=3) as pool:
        count = sum(pool.map(lambda entry: process(entry, args.action == "fetch"), entries))
    print(f"Verified {count}/{len(entries)} Poly Haven files (SHA-256).")
    return 0 if count == len(entries) else 1


if __name__ == "__main__":
    raise SystemExit(main())
