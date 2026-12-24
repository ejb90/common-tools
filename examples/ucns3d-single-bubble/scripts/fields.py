"""Strict 2D UCNS3D snapshot reader and CFD9 reductions."""

import re
import xml.etree.ElementTree as ET
from pathlib import Path

import numpy as np
import pyvista as pv


def time_value(mesh):
    if "TimeValue" not in mesh.field_data:
        raise ValueError("Snapshot has no physical TimeValue")
    values = np.asarray(mesh.field_data["TimeValue"]).ravel()
    if values.size != 1 or not np.isfinite(values[0]):
        raise ValueError("Expected one finite TimeValue")
    return float(values[0])


def safe_piece(root, source):
    path = (root / source).resolve()
    if not path.is_relative_to(root.resolve()) or not path.is_file():
        raise ValueError(f"Missing or unsafe PVTU piece: {source}")
    return path


def snapshots(root):
    root = Path(root)
    paths = list(root.glob("*.pvtu")) or list(root.glob("*.vtu"))
    if len(paths) < 2:
        raise ValueError("At least two complete physical snapshots are required")
    paths.sort(key=lambda p: (tuple(map(int, re.findall(r"\d+", p.stem))), p.name))
    seen = set()
    for path in paths:
        sources = []
        if path.suffix == ".pvtu":
            pieces = ET.parse(path).findall(".//Piece")
            if not pieces:
                raise ValueError("PVTU has no pieces")
            sources = [safe_piece(path.parent, item.attrib["Source"]) for item in pieces]
            if len(set(sources)) != len(sources):
                raise ValueError("Repeated PVTU piece")
        mesh = pv.read(path)
        if not isinstance(mesh, pv.DataSet):
            raise ValueError("Expected one assembled dataset")
        t = time_value(mesh)
        if t in seen:
            raise ValueError("Duplicate snapshot time; choose one restart segment explicitly")
        seen.add(t)
        for piece in sources:
            if not np.isclose(time_value(pv.read(piece)), t, rtol=1e-8, atol=1e-12):
                raise ValueError("Inconsistent PVTU/piece timestamps")
        yield path, t, mesh


def histories(root, study):
    p = study["physics"]
    rows = []
    for _, time, mesh in snapshots(root):
        if mesh.n_cells == 0 or not np.all(np.isfinite(mesh.points)):
            raise ValueError("Empty mesh or invalid points")
        if np.ptp(mesh.points[:, 2]) > 1e-12:
            raise ValueError("Only a 2D XY mesh is supported")
        ghost = np.asarray(mesh.cell_data.get("vtkGhostType", np.zeros(mesh.n_cells)))
        # Duplicate/hidden/refined ghost cells are excluded, never integrated twice.
        keep = ghost == 0
        if not np.any(keep):
            raise ValueError("No owned cells")
        mesh = mesh.extract_cells(keep)
        areas = np.asarray(mesh.compute_cell_sizes()["Area"])
        if not np.all(np.isfinite(areas)) or np.any(areas <= 0):
            raise ValueError("Expected positive finite XY cell areas")
        centers = mesh.cell_centers().points
        pressure = np.asarray(mesh.cell_data[p["pressure_field"]]).reshape(-1)
        fraction = np.asarray(mesh.cell_data[p["fraction_field"]]).reshape(-1)
        if pressure.size != mesh.n_cells or fraction.size != mesh.n_cells:
            raise ValueError("Expected scalar cell fields")
        if not np.all(np.isfinite(pressure)) or np.any(pressure <= 0):
            raise ValueError("Invalid pressure")
        tol = p["fraction_tolerance"]
        if (
            not np.all(np.isfinite(fraction))
            or np.any(fraction < -tol)
            or np.any(fraction > 1 + tol)
        ):
            raise ValueError("Invalid volume fraction")
        center = np.asarray(p["target_center"])
        target = np.sum((centers[:, :2] - center) ** 2, axis=1) <= p["target_radius"] ** 2
        if not np.any(target):
            raise ValueError("Target has no cells")
        weights = areas[target]
        rows.append(
            {
                "time": time,
                "p95_target": float(np.percentile(pressure[target], 95)),
                "mean_p_target": float(np.average(pressure[target], weights=weights)),
                "bubble_fraction_target": float(np.average(fraction[target], weights=weights)),
                "target_n_cells": int(target.sum()),
            }
        )
    times = np.array([row["time"] for row in rows])
    tol = p["time_tolerance"]
    if np.any(np.diff(times) <= 0):
        raise ValueError("Nonmonotonic snapshots; choose one restart segment explicitly")
    if abs(times[0]) > tol or abs(times[-1] - p["final_time"]) > tol:
        raise ValueError("Incomplete physical time window")
    if np.any(np.diff(times) > p["output_interval"] + tol):
        raise ValueError("Missing output interval")
    return rows


def summarise(rows, study):
    times = np.array([r["time"] for r in rows])
    p95 = np.array([r["p95_target"] for r in rows])
    mean = np.array([r["mean_p_target"] for r in rows])
    fraction = np.array([r["bubble_fraction_target"] for r in rows])
    incident = study["p_incident"]
    impulse = float(np.trapezoid(np.maximum(mean - study["physics"]["pressure"], 0), times))
    return {
        "Ap95_target": float(p95.max() / incident),
        "Mbad_target": float(fraction.max()),
        "Ip_target": impulse / (incident * study["t_ref"]),
        "Ap95_target_time": float(times[p95.argmax()]),
        "Mbad_target_time": float(times[fraction.argmax()]),
        "Ip_target_raw": impulse,
        "n_files": len(rows),
        "time_start": float(times[0]),
        "time_end": float(times[-1]),
        "p_incident": incident,
        "t_ref": study["t_ref"],
    }
