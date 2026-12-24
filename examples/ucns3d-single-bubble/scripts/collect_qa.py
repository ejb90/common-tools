"""Collect a terminal suite's verified published results with one QA writer."""

import argparse
import os
import shutil
import tempfile
from pathlib import Path

import common_analysis as ca
import duckdb
from common import inventory, read_json, write_json
from common_qa.ingest import ingest_runs
from common_qa.ingest.settings import load_settings
from common_workflows import LocalResultStore, diagnose

BASE = Path(__file__).resolve().parents[1]


def collect(run, result_store, destination, expected_cases=6):
    destination = Path(destination).resolve()
    if destination.exists():
        raise ValueError("Destination exists; choose a new export (no UID clobbering)")
    report = diagnose(Path(run).resolve())
    selected = [s for s in report.steps if s.address.endswith("/analyse")]
    if len(selected) != expected_cases or any(s.state != "succeeded" for s in report.steps):
        raise ValueError("Suite incomplete or failed; refusing complete database publication")
    store = LocalResultStore(Path(result_store).resolve())
    destination.parent.mkdir(parents=True, exist_ok=True)
    stage = Path(tempfile.mkdtemp(prefix=".qa-", dir=destination.parent))
    previous = Path.cwd()
    try:
        catalogue = []
        models = set()
        uids = set()
        rows = []
        for index, step in enumerate(selected, start=1):
            if not step.result_id:
                raise ValueError(f"No published analysis: {step.address}")
            manifest = store.verify(step.result_id)
            relative = Path("artifacts") / f"case-{index}"
            target = stage / relative
            store.materialize(manifest.id, target, inputs=[], artifacts=["qa", "analysis"])
            metadata = read_json(target / "qa/metadata.json")
            ca.open(target / "analysis")
            if metadata["model"] in models or metadata["uid"] in uids:
                raise ValueError("Duplicate physical case or UID in suite")
            models.add(metadata["model"])
            uids.add(metadata["uid"])
            rows.append((relative / "qa", metadata))
            catalogue.append(
                {
                    "address": step.address,
                    "result": manifest.model_dump(mode="json"),
                    "artifact": str(relative / "qa"),
                    "uid": metadata["uid"],
                }
            )
        modes = {item[1]["mode"] for item in rows}
        if len(modes) != 1:
            raise ValueError("Cannot combine synthetic and real results")
        settings = load_settings(BASE / "config/qa-ingest.toml")
        settings["database"]["path"] = str(stage / "runs.duckdb")
        os.chdir(stage)  # Store relative artifact paths, not staging-directory paths.
        ingest_runs(rows, settings)
        with duckdb.connect(str(stage / "runs.duckdb"), read_only=True) as db:
            if db.execute("SELECT count(*) FROM runs").fetchone()[0] != expected_cases:
                raise ValueError("QA row count mismatch")
        write_json(
            stage / "catalogue.json",
            {
                "run_id": report.run_id,
                "mode": next(iter(modes)),
                "cases": catalogue,
                "steps": [
                    {"address": s.address, "attempt": s.attempt_id, "archives": s.archives}
                    for s in report.steps
                    if s.kind == "task"
                ],
            },
        )
        (stage / "qa-settings.toml").write_text(
            '[database]\npath = "runs.duckdb"\nartifact_root = "."\n'
        )
        write_json(stage / "checksums.json", inventory(stage))
        os.chdir(previous)
        stage.rename(destination)
    except BaseException:
        os.chdir(previous)
        shutil.rmtree(stage, ignore_errors=True)
        raise
    return destination


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", type=Path)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--result-store", type=Path, default=BASE / "results")
    parser.add_argument("--expected-cases", type=int, default=6)
    args = parser.parse_args()
    print(collect(args.run, args.result_store, args.destination, args.expected_cases))
