"""Python specification. Importing defines the suite without executing it."""

import os
import shlex
import sys
from pathlib import Path

from common_workflows import (
    Archive,
    Input,
    Output,
    ParameterSpace,
    Parametrisation,
    Result,
    Task,
    Workflow,
)

BASE = Path(__file__).resolve().parent


def build(runtime=None, archive_root=None, result_store=None, venv_home=None):
    runtime = Path(runtime or BASE / "config/runtime.toml").resolve()
    archive = Archive(
        name="backup",
        destination=Path(archive_root or BASE / "archives"),
        # Keep verified outputs matching any include pattern, relative to the task workspace.
        # A directory match keeps its descendants.
        include=["inputs", "raw", "analysis", "qa", "*.json", "*.html"],
        # Exclusions win. ** spans zero or more levels, so skip duplicate QA HTML reports.
        exclude=["qa/**/*.html", "**/__pycache__", "**/*.pyc"],
    )
    # Activate the submitting environment inside each task shell.
    venv_home = Path(venv_home or os.environ.get("VIRTUAL_ENV", sys.prefix)).absolute()
    if not (venv_home / "bin/activate").is_file():
        raise ValueError(f"Submitting environment has no activation script: {venv_home}")

    def commands(command):
        return [f"source {shlex.quote(str(venv_home))}/bin/activate", command]

    def helpers():
        return [
            # Glob matches keep their basenames, so stage support modules separately.
            # Octal permissions apply to each staged copy.
            Input(
                source=BASE / "scripts/*.py", glob=True, destination="scripts", permissions=0o644
            ),
            Input(
                source=BASE / "scripts/support/*.py",
                glob=True,
                destination="scripts/support",
                permissions=0o644,
            ),
            Input(source=BASE / "config/physics.toml", destination="physics.toml"),
            Input(source=runtime, destination="runtime.toml"),
        ]

    task_build = Task(
        name="prepare",
        inputs=helpers(),
        commands=commands("python scripts/prepare_case.py --from-workflow"),
        outputs=[Output(path="inputs", kind="directory")],
        archive=archive,
    )
    task_simulate = Task(
        name="solve",
        inputs=[
            *helpers(),
            # Stage the verified inputs from this case's prepare task.
            Input(producer="bubble/prepare", source="inputs", destination="inputs"),
        ],
        commands=commands("python scripts/run_ucns3d.py"),
        outputs=[Output(path="raw", kind="directory")],
        archive=archive,
    )

    task_analyse = Task(
        name="analyse",
        inputs=[
            *helpers(),
            # Stage the solver output from the same case.
            Input(producer="bubble/solve", source="raw", destination="raw"),
        ],
        commands=commands("python scripts/analyse.py"),
        outputs=[
            Output(path="analysis", kind="directory"),
            Output(path="qa", kind="directory"),
            Output(path="summary.json"),
            Output(path="report.html"),
        ],
        archive=archive,
        # Publish the analysis and QA bundles for collection.
        result=Result(
            name="sbi-analysis",
            include_inputs=False,
            artifacts={"analysis": "analysis", "qa": "qa"},
        ),
    )

    wf = Workflow(
        name="bubble",
        tasks=[task_build, task_simulate, task_analyse],
    )

    # Run one case per material and radius combination, with up to two in flight.
    ps = ParameterSpace(
        name="sbi",
        max_parallel=2,
        result_store=Path(result_store or BASE / "results"),
        template=wf,
        axes={
            "material": Parametrisation(values=["helium", "krypton"]),
            "radius_mm": Parametrisation(values=[0.25, 0.5, 0.75]),
        },
    )

    return ps


workflow = build(os.environ.get("SBI_RUNTIME"))

# Model catalogue alternative: uncomment this block to replace the parameter grid.
# from common_workflows import Suite
#
# workflow = Suite(
#     name="sbi",
#     workflow=workflow.template,
#     directories=[BASE / "models"],
#     max_parallel=2,
#     result_store=workflow.result_store,
# )

if __name__ == "__main__":
    from common_workflows import conduct

    result = conduct(workflow, directory=BASE / "runs/python", jobs=2)
    raise SystemExit(0 if result.status == "succeeded" else 1)
