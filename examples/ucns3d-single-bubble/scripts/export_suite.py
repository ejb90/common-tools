"""Export a terminal workflow, its step archives and a portable QA snapshot."""

import argparse
import shutil
import sqlite3
import tempfile
from pathlib import Path

import common_analysis as ca
import duckdb
from collect_qa import collect
from common import inventory, read_json, verify, write_json
from common_workflows import Archive, diagnose
from common_workflows.archiving import _step_archive, publish
from common_workflows.files import _directory
from common_workflows.store import Store

BASE = Path(__file__).resolve().parents[1]


def check_export(root):
    root = Path(root).resolve()
    verify(root, read_json(root / "checksums.json"))
    qa = root / "qa-store"
    verify(qa, read_json(qa / "checksums.json"))
    with duckdb.connect(str(qa / "runs.duckdb"), read_only=True) as db:
        for (artifact,) in db.execute("SELECT artifact FROM runs").fetchall():
            bundle = (qa / artifact).resolve()
            if not bundle.is_relative_to(qa) or not (bundle / "metadata.json").is_file():
                raise ValueError("Invalid portable artifact location")
            ca.open(bundle.parent / "analysis")
    return root


def export(run, result_store, destination, expected_cases=6):
    run = Path(run).resolve()
    destination = Path(destination).resolve()
    if destination.exists():
        raise ValueError("Export destination exists")
    report = diagnose(run)
    if any(s.state != "succeeded" for s in report.steps):
        raise ValueError("Only a fully successful terminal suite can be exported")
    db = Store(run)
    with db.read() as connection:
        steps = db.execution(connection)
    destination.parent.mkdir(parents=True, exist_ok=True)
    stage = Path(tempfile.mkdtemp(prefix=".suite-", dir=destination.parent))
    try:
        collect(run, result_store, stage / "qa-store", expected_cases)
        source = stage / "example"
        source.mkdir()
        for name in (
            "workflow.py",
            "workflow.yaml",
            "pyproject.toml",
            "uv.lock",
            "README.md",
            "PLAN.md",
        ):
            shutil.copy2(BASE / name, source / name)
        for name in ("config", "scripts", "models"):
            shutil.copytree(
                BASE / name, source / name, ignore=shutil.ignore_patterns("__pycache__", "*.pyc")
            )
        # Immutable captured inputs hold the actual runtime configuration used.
        # Include a consistent terminal run snapshot, not a live SQLite file copy.
        diagnostics = stage / "workflow"
        diagnostics.mkdir()
        write_json(diagnostics / "diagnostics.json", report.model_dump(mode="json"))
        for path in run.glob("*.sqlite*"):
            if path.suffix in {".sqlite", ".sqlite3"}:
                with (
                    sqlite3.connect(f"file:{path}?mode=ro", uri=True) as src,
                    sqlite3.connect(diagnostics / path.name) as dst,
                ):
                    src.backup(dst)
        for path in run.glob("*.json"):
            shutil.copy2(path, diagnostics / path.name)
        catalogue = []
        for step in (s for s in report.steps if s.kind == "task"):
            for name, location in step.archives.items():
                origin = Path(location)
                if not origin.is_dir():
                    raise ValueError(f"Missing archive: {location}")
                expected = {
                    item.path: ("directory:" if item.kind == "directory" else "") + item.sha256
                    for item in step.outputs
                    if item.sha256
                }
                # Recompute the archive selection from the saved profile and verified outputs.
                resolved = steps[step.address]
                profile = next(profile for profile in resolved.archives if profile.name == name)
                _, selected, _ = _step_archive(
                    profile,
                    expected,
                    _directory(resolved, db.workspace),
                    run_id=report.run_id,
                    address=step.address,
                    attempt=step.attempt_id,
                )
                expected = {str(path): digest for path, digest in selected.items()}
                original = read_json(origin / "manifest.json")
                if original["outputs"] != expected:
                    raise ValueError(f"Archive inventory disagrees with run evidence: {location}")
                target = publish(
                    Archive(name=name, destination=stage / "step-archives"),
                    origin / "files",
                    expected,
                    run_id=report.run_id,
                    address=step.address,
                    attempt=step.attempt_id,
                )
                relative = target.relative_to(stage)
                catalogue.append(
                    {
                        "address": step.address,
                        "attempt": step.attempt_id,
                        "profile": name,
                        "path": str(relative),
                    }
                )
        write_json(stage / "archive-catalogue.json", catalogue)
        write_json(stage / "checksums.json", inventory(stage))
        check_export(stage)
        stage.rename(destination)
    except BaseException:
        shutil.rmtree(stage, ignore_errors=True)
        raise
    return destination


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--run", type=Path)
    parser.add_argument("--result-store", type=Path, default=BASE / "results")
    parser.add_argument("--expected-cases", type=int, default=6)
    parser.add_argument("--verify-only", action="store_true")
    args = parser.parse_args()
    if args.verify_only:
        print(check_export(args.destination))
    else:
        if args.run is None:
            parser.error("--run is required unless --verify-only")
        print(export(args.run, args.result_store, args.destination, args.expected_cases))
