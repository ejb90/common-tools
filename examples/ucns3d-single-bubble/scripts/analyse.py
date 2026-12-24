"""Store validated reduced histories and export a common-qa artifact bundle."""

import html
import shutil
from pathlib import Path

import common_analysis as ca
import pyarrow as pa
import pyarrow.dataset as ds
import pyarrow.parquet as pq
from common import provenance, read_json, source_inventory, verify, write_json
from fields import histories, summarise

FIELDS = {
    "p95_target": ("Pa", "Unweighted cell-pressure 95th percentile in target"),
    "mean_p_target": ("Pa", "Area-weighted mean target pressure"),
    "bubble_fraction_target": ("1", "Area-weighted bubble volume fraction in target"),
    "target_n_cells": ("1", "Number of owned cells with centres inside target"),
}


def analyse():
    study = read_json("raw/study.json")
    completion = read_json("raw/completion.json")
    verify("raw", completion["files"])
    if read_json("raw/provenance.json")["sources"] != source_inventory(Path(__file__).parent):
        raise ValueError("Helper sources changed after preparation")
    rows = histories("raw", study)
    table = pa.Table.from_pylist(rows)
    series = ca.TimeSeries(
        ds.dataset(table),
        "s",
        {
            name: ca.Field(unit, description, source_name=name, source_units=unit)
            for name, (unit, description) in FIELDS.items()
        },
    )
    ca.Run(
        {"target_history": series},
        {
            "source": completion["mode"],
            "material": study["material"],
            "radius_mm": study["radius_mm"],
            "metric_schema": "sbi-v1",
        },
    ).write("analysis")
    reopened = ca.open("analysis")
    saved = reopened["target_history"].source.to_table().sort_by("time")
    if saved.to_pylist() != rows:
        raise ValueError("Stored history does not match reduction")
    summary = summarise(saved.to_pylist(), study)
    runtime = study["runtime"]
    model = (
        f"sbi-{study['material']}-r{study['radius_mm']:g}mm-"
        f"h{study['mesh']['requested_h']:.8g}-t{study['physics']['final_time']:.8g}-"
        f"{runtime['profile']}-{runtime['mode']}-sbi-v1"
    )
    qa = Path("qa")
    qa.mkdir()
    metadata = {
        "uid": completion["uid"],
        "name": model,
        "model": model,
        "version": runtime["version"],
        "date": completion["date"],
        "status": "succeeded",
        "material": study["material"],
        "radius_mm": study["radius_mm"],
        "mesh_cells": study["mesh_cells"],
        "profile": runtime["profile"],
        "mode": runtime["mode"],
        "wallclock": completion["wallclock"],
        **summary,
    }
    write_json(qa / "metadata.json", metadata)
    pq.write_table(saved, qa / "metrics.parquet")
    write_json(qa / "summary.json", summary)
    write_json(
        qa / "schema.json",
        {
            "time": {"units": "s"},
            **{
                name: {"units": unit, "description": description}
                for name, (unit, description) in FIELDS.items()
            },
            "scalar_units": {
                "Ap95_target": "1",
                "Mbad_target": "1",
                "Ip_target": "1",
                "Ip_target_raw": "Pa s",
                "t_ref": "s",
                "p_incident": "Pa",
            },
        },
    )
    write_json(
        qa / "provenance.json",
        {
            **provenance(),
            "study": study,
            "solver": completion,
            "preparation": read_json("raw/provenance.json"),
        },
    )
    write_json("summary.json", summary)
    report = (
        "<!doctype html><meta charset='utf-8'><title>SBI result</title>"
        f"<h1>{html.escape(model)}</h1><p>Execution: {completion['mode']}</p>"
        "<p>Mbad_target is a volume fraction, not mass. XY cell areas are used.</p>"
        f"<pre>{html.escape(str(summary))}</pre>"
    )
    Path("report.html").write_text(report)
    shutil.copy2("report.html", qa / "report.html")


if __name__ == "__main__":
    analyse()
