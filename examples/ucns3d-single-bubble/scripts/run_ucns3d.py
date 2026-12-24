"""Run one solver invocation and inventory its validated outputs."""

import shutil
import subprocess
import time
from datetime import UTC, datetime
from pathlib import Path
from uuid import uuid4

import numpy as np
import pyvista as pv
from common import inventory, read_json, sha256, source_inventory, write_json
from fields import histories


def synthetic(root, study):
    """Deterministic VTK fixture producer, never a physical solver approximation."""
    p = study["physics"]
    d = p["domain"]
    mesh = pv.RectilinearGrid(
        np.linspace(d["xmin"], d["xmax"], 65), np.linspace(d["ymin"], d["ymax"], 41), [0.0]
    )
    mesh = mesh.cast_to_unstructured_grid()
    n = round(p["final_time"] / p["output_interval"])
    for i, t in enumerate(np.linspace(0.0, p["final_time"], n + 1)):
        mesh.field_data["TimeValue"] = np.array([t])
        factor = (1.0 if study["material"] == "helium" else 1.1) * study["radius_mm"]
        mesh.cell_data[p["pressure_field"]] = np.full(
            mesh.n_cells, p["pressure"] * (1 + factor * i / n)
        )
        mesh.cell_data[p["fraction_field"]] = np.full(mesh.n_cells, 0.01 * factor * i / n)
        mesh.save(root / f"OUT_{i:06d}.vtu")
    (root / "solver.stdout").write_text("SYNTHETIC fixture completed; no UCNS3D execution\n")
    (root / "solver.stderr").write_text("")


def run():
    study = read_json("inputs/study.json")
    runtime = study["runtime"]
    if read_json("inputs/provenance.json")["sources"] != source_inventory(Path(__file__).parent):
        raise ValueError("Helper sources changed after preparation")
    raw = Path("raw")
    raw.mkdir()  # Fresh output only; prior successful outputs are immutable.
    for path in Path("inputs").iterdir():
        if path.is_dir():
            shutil.copytree(path, raw / path.name)
        else:
            shutil.copy2(path, raw / path.name)
    started = datetime.now(UTC).isoformat()
    begin = time.monotonic()
    command = []
    executable_hash = None
    if runtime["mode"] == "synthetic":
        synthetic(raw, study)
    else:
        executable = shutil.which(runtime["executable"])
        if executable is None:
            raise ValueError("UCNS3D executable not found; configure runtime.toml")
        executable = str(Path(executable).resolve())
        executable_hash = sha256(executable)
        command = [*runtime["launcher"], executable]
        with (raw / "solver.stdout").open("wb") as out, (raw / "solver.stderr").open("wb") as err:
            result = subprocess.run(
                command,
                cwd=raw,
                stdout=out,
                stderr=err,
                check=False,
                timeout=runtime["wall_clock_limit"],
            )
        write_json(raw / "process.json", {"exit_code": result.returncode, "command": command})
        if result.returncode:
            raise RuntimeError(f"UCNS3D failed with exit code {result.returncode}")
    rows = histories(raw, study)
    write_json(
        raw / "completion.json",
        {
            "uid": uuid4().hex,
            "date": started,
            "status": "succeeded",
            "mode": runtime["mode"],
            "version": runtime["version"],
            "command": command,
            "executable_sha256": executable_hash,
            "exit_code": 0,
            "wallclock": time.monotonic() - begin,
            "time_end": rows[-1]["time"],
            "files": inventory(raw),
        },
    )


if __name__ == "__main__":
    run()
