"""Generate one isolated CFD9 case-407 input directory."""

import argparse
import os
import shutil
from dataclasses import asdict
from pathlib import Path

import yaml
from common import config, provenance, write_json
from support.generate_cases import (
    Bubble,
    CaseConfig,
    Domain,
    Material,
    generate_case,
    mesh_resolution_from_h,
    normal_shock_state,
)


def prepare(material, radius_mm):
    p, runtime = config()
    if p["shock_mach"] <= 1 or p["pressure"] <= 0 or p["reference_length"] <= 0:
        raise ValueError("Expected a supersonic shock and positive pressure/reference length")
    if p["air"]["sound_speed"] <= 0 or any(
        m["density"] <= 0 or m["gamma"] <= 1 for m in (p["air"], *p["materials"].values())
    ):
        raise ValueError("Invalid material state")
    radius = radius_mm * 1e-3
    domain = Domain(**p["domain"])
    if not 0 < radius < min(-domain.xmin, domain.xmax, -domain.ymin, domain.ymax):
        raise ValueError("Bubble must fit inside domain")
    x, y = p["target_center"]
    target_radius = p["target_radius"]
    if target_radius <= 0 or not (
        domain.xmin <= x - target_radius < x + target_radius <= domain.xmax
        and domain.ymin <= y - target_radius < y + target_radius <= domain.ymax
    ):
        raise ValueError("Target must fit inside the domain")
    if not domain.xmin < p["shock_position_x"] < -radius:
        raise ValueError("Shock must start ahead of the bubble")
    if p["output_interval"] <= 0 or p["final_time"] < p["output_interval"]:
        raise ValueError("Invalid physical output window")
    air = Material("air", **p["air"])
    gas = Material(material, **p["materials"][material])
    shock = normal_shock_state(p["shock_mach"], air, p["pressure"], direction="left-to-right")
    mesh = mesh_resolution_from_h(
        domain, p["reference_length"] / p["cells_per_reference_diameter"], p["buffer_factor"]
    )
    case = CaseConfig(
        name="inputs",
        description=f"Single {material} bubble, radius {radius_mm} mm",
        ambient_material=air,
        shock=shock,
        domain=domain,
        mesh=mesh,
        shock_position_x=p["shock_position_x"],
        final_time=p["final_time"],
        output_interval=p["output_interval"],
        bubbles=(Bubble(gas, (0.0, 0.0, 0.0), 2 * radius, pressure=p["pressure"]),),
        characteristic_length=2 * radius,
        reynolds_number=p["reynolds_number"],
        cfl=p["cfl"],
        wall_clock_limit=runtime["wall_clock_limit"],
    )
    if Path("inputs").exists():
        raise ValueError("Refusing to overwrite inputs")
    generate_case(Path.cwd(), case)
    write_json(
        "inputs/study.json",
        {
            "material": material,
            "radius_mm": radius_mm,
            "physics": p,
            "runtime": runtime,
            "mesh": asdict(mesh),
            "mesh_cells": mesh.cell_count,
            "cells_per_bubble_diameter": 2 * radius / mesh.requested_h,
            "p_incident": shock.post_shock_pressure,
            "t_ref": p["reference_length"] / shock.shock_speed,
        },
    )
    write_json("inputs/provenance.json", provenance())
    replay = Path("inputs/replay")
    replay.mkdir()
    shutil.copytree(
        Path(__file__).parent,
        replay / "scripts",
        ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
    )
    for name in ("physics.toml", "runtime.toml"):
        shutil.copy2(name, replay / name)


def workflow_parameters(environment):
    """Read either a staged Suite model or the ParameterSpace's captured choices."""
    if "CW_MODEL_INPUTS" in environment:
        path = Path(environment["CW_MODEL_INPUTS"]) / "model.yaml"
        model = yaml.safe_load(path.read_text())
        if not isinstance(model, dict):
            raise ValueError("model.yaml must contain a metadata mapping")
        material, radius = model["material"], model["radius_mm"]
        if not isinstance(material, str) or type(radius) not in (int, float):
            raise ValueError("Model requires a material string and numeric radius_mm")
        return material, float(radius), path
    return environment["CW_PARAM_MATERIAL"], float(environment["CW_PARAM_RADIUS_MM"]), None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--from-workflow",
        action="store_true",
        help="Read staged model metadata or parameter-space environment",
    )
    parser.add_argument("--material")
    parser.add_argument("--radius-mm", type=float)
    args = parser.parse_args()
    if args.from_workflow:
        if args.material is not None or args.radius_mm is not None:
            parser.error("Use --from-workflow or explicit material/radius arguments")
        material, radius, model_path = workflow_parameters(os.environ)
    else:
        if args.material is None or args.radius_mm is None:
            parser.error("Supply --material and --radius-mm, or --from-workflow")
        material, radius, model_path = args.material, args.radius_mm, None
    prepare(material, radius)
    if model_path is not None:
        shutil.copy2(model_path, "inputs/model.yaml")


if __name__ == "__main__":
    main()
