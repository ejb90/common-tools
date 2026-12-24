"""Contract checks plus the complete synthetic integration path."""

import importlib.util
import os
import shutil
import subprocess
import sys
from pathlib import Path

import common_analysis as ca
import duckdb
import numpy as np
import pyarrow.parquet as pq
import pytest
import pyvista as pv
import yaml
from collect_qa import collect
from common import read_json
from common_workflows import conduct, diagnose, load_spec, resolve, resume
from export_suite import check_export, export
from fields import histories, summarise

BASE = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("sbi_workflow", BASE / "workflow.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
build = module.build


@pytest.fixture(autouse=True)
def submitting_venv(monkeypatch):
    # Direct pytest execution need not have sourced activate; uv run sets this.
    monkeypatch.setenv("VIRTUAL_ENV", sys.prefix)


def test_task_activates_submitting_venv():
    workflow = build()
    activation = workflow.template.tasks[0].commands[:-1]
    result = subprocess.run(
        [
            "/bin/bash",
            "-ec",
            "\n".join(
                [*activation, "python -c 'import sys; import common_analysis; print(sys.prefix)'"]
            ),
        ],
        env={"PATH": "/usr/bin:/bin"},
        text=True,
        capture_output=True,
        check=True,
    )
    assert Path(result.stdout.strip()) == Path(sys.prefix)


def test_equivalent_specs(monkeypatch):
    monkeypatch.chdir(BASE)
    for layers, runtime in [([], "runtime.toml"), ([BASE / "config/smoke.yaml"], "synthetic.toml")]:
        yaml, _ = load_spec(BASE / "workflow.yaml", *layers)
        python = build(BASE / "config" / runtime)
        a, b = resolve(yaml), resolve(python)
        assert {k: v.model_dump(mode="json") for k, v in a.items()} == {
            k: v.model_dump(mode="json") for k, v in b.items()
        }
        tasks = [v for v in a.values() if not v.children]
        assert len(tasks) == 18
        for i in range(1, 7):
            assert a[f"sbi/case-{i}/solve"].inputs[-1].producer == f"sbi/case-{i}/prepare"
            assert a[f"sbi/case-{i}/analyse"].inputs[-1].producer == f"sbi/case-{i}/solve"


@pytest.fixture
def known_series(tmp_path):
    study = {
        "physics": {
            "pressure_field": "pressure",
            "fraction_field": "volume_fraction2",
            "fraction_tolerance": 1e-8,
            "time_tolerance": 1e-10,
            "target_center": [1.5, 0.5],
            "target_radius": 10.0,
            "pressure": 10.0,
            "final_time": 2.0,
            "output_interval": 1.0,
        },
        "p_incident": 20.0,
        "t_ref": 2.0,
    }
    for i in range(3):
        mesh = pv.RectilinearGrid([0.0, 1.0, 3.0], [0.0, 1.0], [0.0]).cast_to_unstructured_grid()
        mesh.field_data["TimeValue"] = [float(i)]
        mesh.cell_data["pressure"] = [10.0, 10.0 + 10 * i]
        mesh.cell_data["volume_fraction2"] = [0.1, 0.4]
        mesh.save(tmp_path / f"OUT_{i}.vtu")
    return tmp_path, study


def test_independent_metric_values(known_series):
    root, study = known_series
    rows = histories(root, study)
    assert [r["mean_p_target"] for r in rows] == pytest.approx([10.0, 50 / 3, 70 / 3])
    assert rows[-1]["p95_target"] == pytest.approx(29.0)
    result = summarise(rows, study)
    assert result["Ap95_target"] == pytest.approx(29 / 20)
    assert result["Mbad_target"] == pytest.approx(0.3)
    assert result["Ip_target"] == pytest.approx(1 / 3)


@pytest.mark.parametrize(
    "problem",
    [
        "missing-time",
        "duplicate-time",
        "nonmonotonic",
        "nan",
        "fraction",
        "empty-target",
        "missing-frame",
        "end-time",
        "volume",
    ],
)
def test_reject_invalid_data(known_series, problem):
    root, study = known_series
    path = root / "OUT_1.vtu"
    mesh = pv.read(path)
    if problem == "missing-time":
        del mesh.field_data["TimeValue"]
    elif problem == "duplicate-time":
        mesh.field_data["TimeValue"] = [0.0]
    elif problem == "nonmonotonic":
        mesh.field_data["TimeValue"] = [3.0]
    elif problem == "nan":
        mesh.cell_data["pressure"][0] = np.nan
    elif problem == "fraction":
        mesh.cell_data["volume_fraction2"][0] = 1.2
    elif problem == "empty-target":
        study["physics"]["target_center"] = [100.0, 100.0]
    elif problem == "missing-frame":
        path.unlink()
    elif problem == "end-time":
        study["physics"]["final_time"] = 3.0
    elif problem == "volume":
        mesh.points[0, 2] = 1.0
    if problem != "missing-frame":
        mesh.save(path)
    with pytest.raises(ValueError):
        histories(root, study)


def test_ghost_cells_excluded(known_series):
    root, study = known_series
    for path in root.glob("*.vtu"):
        mesh = pv.read(path)
        mesh.cell_data["vtkGhostType"] = np.array([0, 1], dtype=np.uint8)
        mesh.save(path)
    rows = histories(root, study)
    assert all(r["target_n_cells"] == 1 and r["mean_p_target"] == 10.0 for r in rows)


def pvtu(piece):
    return f'''<VTKFile type="PUnstructuredGrid" version="0.1" byte_order="LittleEndian">
<PUnstructuredGrid GhostLevel="0">
<PPointData/><PCellData><PDataArray type="Float64" Name="pressure"/>
<PDataArray type="Float64" Name="volume_fraction2"/></PCellData>
<PPoints><PDataArray type="Float64" NumberOfComponents="3"/></PPoints>
<Piece Source="{piece}"/></PUnstructuredGrid></VTKFile>'''


@pytest.mark.parametrize("invalid", [False, "missing", "unsafe", "duplicate"])
def test_partition_manifest(known_series, invalid):
    root, study = known_series
    for i in range(3):
        source = f"OUT_{i}.vtu"
        if invalid == "missing":
            source = "absent.vtu"
        if invalid == "unsafe":
            source = "../outside.vtu"
        text = pvtu(source)
        if invalid == "duplicate":
            text = text.replace(f'<Piece Source="{source}"/>', f'<Piece Source="{source}"/>' * 2)
        (root / f"OUT_{i}.pvtu").write_text(text)
    if invalid:
        with pytest.raises(ValueError):
            histories(root, study)
    else:
        assert len(histories(root, study)) == 3


def model_suite(entry, tmp_path):
    """Activate the exact commented alternative without modifying the example."""
    if entry == "models-python":
        lines = (BASE / "workflow.py").read_text().split("# Model catalogue alternative:", 1)[1]
        block = "\n".join(
            line[2:] if line.startswith("# ") else ""
            for line in lines.splitlines()[1:]
            if line.startswith("#")
        )
        namespace = {
            "BASE": BASE,
            "workflow": build(
                BASE / "config/synthetic.toml", tmp_path / "archives", tmp_path / "results"
            ),
        }
        exec(compile(block, "<commented Python suite>", "exec"), namespace)
        return namespace["workflow"]
    copy = tmp_path / "example"
    copy.mkdir()
    for name in ("scripts", "config", "models"):
        shutil.copytree(
            BASE / name, copy / name, ignore=shutil.ignore_patterns("__pycache__", "*.pyc")
        )
    text = (BASE / "workflow.yaml").read_text()
    block = "\n".join(
        line[2:]
        for line in text.splitlines()
        if line.startswith("# suite:") or line.startswith("#   ")
    )
    document = yaml.safe_load(text)
    del document["parameter_space"]
    document.update(yaml.safe_load(block))
    document["archives"]["backup"]["destination"] = str(tmp_path / "archives")
    document["suite"]["result_store"] = str(tmp_path / "results")
    (copy / "workflow.yaml").write_text(yaml.safe_dump(document))
    return load_spec(copy / "workflow.yaml", copy / "config/smoke.yaml")[0]


def test_model_catalogue_matches_grid(tmp_path, monkeypatch):
    from prepare_case import workflow_parameters

    monkeypatch.chdir(BASE)
    python = model_suite("models-python", tmp_path)
    yaml_suite = model_suite("models-yaml", tmp_path)
    expected = [
        (material, radius) for material in ("helium", "krypton") for radius in (0.25, 0.5, 0.75)
    ]
    selected = python.select()
    assert [model.name for model in selected] == [
        "he_0.25",
        "he_0.5",
        "he_0.75",
        "kr_0.25",
        "kr_0.5",
        "kr_0.75",
    ]
    assert [(m.metadata["material"], m.metadata["radius_mm"]) for m in selected] == expected
    for model, choice in zip(selected, expected, strict=True):
        material, radius, path = workflow_parameters({"CW_MODEL_INPUTS": str(model.directory)})
        assert (material, radius) == choice
        assert path == model.directory / "model.yaml"

    def normalise(value):
        if isinstance(value, dict):
            return {k: normalise(v) for k, v in value.items()}
        if isinstance(value, list):
            return [normalise(v) for v in value]
        if isinstance(value, str):
            return value.replace(str(tmp_path / "example"), "<example>").replace(
                str(BASE), "<example>"
            )
        return value

    a, b = resolve(python), resolve(yaml_suite)
    assert normalise({k: v.model_dump(mode="json") for k, v in a.items()}) == normalise(
        {k: v.model_dump(mode="json") for k, v in b.items()}
    )
    assert sum(not step.children for step in a.values()) == 18


@pytest.mark.parametrize("entry", ["python", "yaml", "models-python", "models-yaml"])
def test_complete_suite(tmp_path, monkeypatch, entry):
    monkeypatch.chdir(BASE)
    monkeypatch.setenv("PATH", str(Path(sys.executable).parent) + os.pathsep + os.environ["PATH"])
    if entry.startswith("models-"):
        workflow = model_suite(entry, tmp_path)
    elif entry == "python":
        workflow = build(
            BASE / "config/synthetic.toml", tmp_path / "archives", tmp_path / "results"
        )
    else:
        override = tmp_path / "storage.yaml"
        override.write_text(
            f"archives:\n  backup:\n    destination: {tmp_path / 'archives'}\n"
            f"parameter_space:\n  result_store: {tmp_path / 'results'}\n"
        )
        workflow, _ = load_spec(BASE / "workflow.yaml", BASE / "config/smoke.yaml", override)
    run = conduct(workflow, directory=tmp_path / "run", jobs=2, stop_after="sbi")
    assert run.status == "paused"
    before = {
        s.address: s.attempt_id
        for s in diagnose(run.directory).steps
        if s.kind == "task" and s.state == "succeeded"
    }
    run = resume(run.directory, jobs=2)
    after = {s.address: s.attempt_id for s in diagnose(run.directory).steps}
    assert all(after[address] == attempt for address, attempt in before.items())
    if run.status != "succeeded":
        for path in run.directory.rglob("stderr"):
            print(path, path.read_text())
    assert run.status == "succeeded"
    report = diagnose(run.directory)
    assert sum(len(s.archives) for s in report.steps) == 18
    assert len(run.results) == 6
    for step in report.steps:
        if step.kind == "task" and step.address.endswith("/analyse"):
            files = Path(step.archives["backup"]) / "files"
            assert (files / "report.html").is_file()
            assert (files / "qa" / "metrics.parquet").is_file()
            assert not (files / "qa" / "report.html").exists()
    store = collect(run.directory, tmp_path / "results", tmp_path / "qa")
    with duckdb.connect(str(store / "runs.duckdb"), read_only=True) as db:
        assert db.execute("SELECT count(*), count(distinct model) FROM runs").fetchone() == (6, 6)
        assert db.execute('SELECT max("Mbad_target") FROM runs').fetchone()[0] == pytest.approx(
            0.00825
        )
        for artifact, ap in db.execute('SELECT artifact, "Ap95_target" FROM runs').fetchall():
            bundle = store / artifact
            assert not Path(artifact).is_absolute()
            rows = pq.read_table(bundle / "metrics.parquet").to_pylist()
            assert ap == pytest.approx(
                max(r["p95_target"] for r in rows)
                / read_json(bundle / "metadata.json")["p_incident"]
            )
            ca.open(bundle.parent / "analysis")
    with pytest.raises(ValueError, match="Destination exists"):
        collect(run.directory, tmp_path / "results", store)
    with pytest.raises(ValueError, match="incomplete"):
        collect(run.directory, tmp_path / "results", tmp_path / "wrong-count", 7)
    portable = export(run.directory, tmp_path / "results", tmp_path / "export")
    moved = tmp_path / "relocated"
    shutil.move(portable, moved)
    assert check_export(moved) == moved
    assert (moved / "workflow/run.sqlite").is_file()
    assert len(list((moved / "example/models").glob("*/model.yaml"))) == 6
    if entry.startswith("models-"):
        for item in report.steps:
            if item.address.endswith("/prepare"):
                archive = Path(item.archives["backup"])
                model = read_json(archive / "files/inputs/study.json")
                definition = yaml.safe_load((archive / "files/inputs/model.yaml").read_text())
                assert (model["material"], model["radius_mm"]) == (
                    definition["material"],
                    definition["radius_mm"],
                )

    (moved / "example/workflow.yaml").write_text("changed")
    with pytest.raises(ValueError, match="changed artifact"):
        check_export(moved)


def test_generated_scientific_case(tmp_path, monkeypatch):
    from prepare_case import prepare

    monkeypatch.chdir(tmp_path)
    shutil.copy2(BASE / "config/physics.toml", "physics.toml")
    shutil.copy2(BASE / "config/runtime.toml", "runtime.toml")
    prepare("helium", 0.5)
    study = read_json("inputs/study.json")
    assert study["mesh_cells"] == 208000
    assert study["cells_per_bubble_diameter"] == pytest.approx(80)
    case = read_json("inputs/case.json")
    assert len(case["bubbles"]) == 1
    assert case["shock"]["left"]["pressure"] > case["shock"]["right"]["pressure"]
    assert case["bubbles"][0]["diameter"] == 0.001
    for name in ("grid.msh", "UCNS3D.DAT", "407.nml", "MULTISPECIES.DAT"):
        assert Path("inputs", name).stat().st_size > 0
    assert Path("inputs/replay/scripts/support/generate_cases.py").is_file()


def test_solver_failure_blocks_analysis(tmp_path, monkeypatch):
    from common_workflows import Parametrisation

    monkeypatch.chdir(BASE)
    monkeypatch.setenv("PATH", str(Path(sys.executable).parent) + os.pathsep + os.environ["PATH"])
    runtime = tmp_path / "failed.toml"
    runtime.write_text(
        (BASE / "config/synthetic.toml").read_text().replace('mode = "synthetic"', 'mode = "real"')
        + '\nexecutable = "/usr/bin/false"\nlauncher = []\n'
    )
    w = build(runtime, tmp_path / "archives", tmp_path / "results")
    w = w.model_copy(
        update={
            "axes": {
                "material": Parametrisation(values=["helium"]),
                "radius_mm": Parametrisation(values=[0.5]),
            }
        }
    )
    run = conduct(w, directory=tmp_path / "run", jobs=2)
    assert run.status == "failed"
    assert not run.results
    report = diagnose(run.directory)
    steps = {s.address: s for s in report.steps}
    assert steps["sbi/case-1/solve"].state == "failed"
    assert steps["sbi/case-1/analyse"].state == "skipped"
    with pytest.raises(ValueError, match="incomplete"):
        collect(run.directory, tmp_path / "results", tmp_path / "qa", 1)
    assert not (tmp_path / "qa").exists()
