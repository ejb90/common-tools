"""Shared captured configuration, provenance and strict file validation."""

import hashlib
import importlib.metadata
import json
import platform
import subprocess
import tomllib
from pathlib import Path
from urllib.parse import unquote, urlsplit


def read_json(path):
    return json.loads(Path(path).read_text())


def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, sort_keys=True, allow_nan=False) + "\n")


def sha256(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def inventory(root):
    root = Path(root)
    return {str(p.relative_to(root)): sha256(p) for p in sorted(root.rglob("*")) if p.is_file()}


def verify(root, files):
    root = Path(root).resolve()
    for name, digest in files.items():
        path = (root / name).resolve()
        if not path.is_relative_to(root) or not path.is_file() or sha256(path) != digest:
            raise ValueError(f"Missing or changed artifact: {name}")


def config():
    with Path("physics.toml").open("rb") as stream:
        physics = tomllib.load(stream)
    with Path("runtime.toml").open("rb") as stream:
        runtime = tomllib.load(stream)
    if runtime["mode"] not in {"real", "synthetic"}:
        raise ValueError("runtime mode must be real or synthetic")
    if runtime["mode"] == "synthetic" and runtime["profile"] != "smoke":
        raise ValueError("Synthetic execution requires smoke profile")
    for key in ("cells_per_reference_diameter", "final_time", "output_interval"):
        if key in runtime:
            physics[key] = runtime[key]
    return physics, runtime


def source_inventory(root):
    root = Path(root)
    return {
        str(p.relative_to(root)): sha256(p)
        for p in sorted(root.rglob("*"))
        if p.is_file() and "__pycache__" not in p.parts
    }


def library_revision(name):
    direct_url = importlib.metadata.distribution(name).read_text("direct_url.json")
    source = json.loads(direct_url) if direct_url else {}
    vcs = source.get("vcs_info", {})
    if vcs.get("vcs") == "git":
        return {
            "url": source["url"],
            "commit": vcs["commit_id"],
            "requested_revision": vcs.get("requested_revision"),
            "modified": None,
        }
    if not source.get("dir_info", {}).get("editable"):
        return {"commit": None, "modified": None}
    origin = Path(unquote(urlsplit(source["url"]).path)).resolve()
    for root in (origin, *origin.parents):
        if (root / ".git").exists():
            commit = subprocess.run(
                ["git", "-C", str(root), "rev-parse", "HEAD"],
                capture_output=True,
                text=True,
                check=True,
            ).stdout.strip()
            dirty = subprocess.run(
                ["git", "-C", str(root), "status", "--porcelain"],
                capture_output=True,
                text=True,
                check=True,
            ).stdout.strip()
            return {"commit": commit, "modified": bool(dirty)}
    return {"commit": None, "modified": None}


def provenance():
    return {
        "python": platform.python_version(),
        "packages": {
            name: importlib.metadata.version(name)
            for name in ("common-workflows", "common-analysis", "common-qa", "pyvista", "numpy")
        },
        "source": "CFD9 b3bac43",
        "sources": source_inventory(Path(__file__).parent),
        "libraries": {
            name: library_revision(name)
            for name in ("common-workflows", "common-analysis", "common-qa")
        },
        "physics_sha256": sha256("physics.toml"),
        "runtime_sha256": sha256("runtime.toml"),
        "metric_schema": "sbi-v1",
    }
