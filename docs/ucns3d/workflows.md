# common-workflows interface

This page documents the UCNS3D workflow in YAML and Python. It stages inputs, runs UCNS3D and analyses output for a parameter grid or named model suite.

* [YAML specification](https://github.com/ejb90/common-tools/blob/main/examples/ucns3d-single-bubble/workflow.yaml)
* [Python specification builder](https://github.com/ejb90/common-tools/blob/main/examples/ucns3d-single-bubble/workflow.py)

| Specification | What it controls |
| --- | --- |
| Configuration and workflow | Select the runtime and define the shared case pipeline. |
| Prepare, solve and analyse | Stage inputs, run UCNS3D and reduce the solver fields. |
| Archive and published results | Retain verified outputs and publish the bundles used by QA. |
| Parameter grid and model suite | Select cases and limit concurrency. |
| Scheduling and recovery | Choose where tasks run and resume a paused run. |

The expandable sections contain specification excerpts and related documentation.

??? note "Configuration and shared inputs"

    YAML defaults `cfg.runtime` to `config/runtime.toml`; adding
    `--spec config/smoke.yaml` selects `config/synthetic.toml`. In Python,
    `build()` accepts a runtime path, and the exported workflow reads `SBI_RUNTIME`.

    Each task stages `physics.toml`, the selected runtime and Python helpers.
    Script globs stage `scripts/*.py` and `scripts/support/*.py` separately with
    permissions `0644`. Tasks activate the submitting virtual environment.
    YAML reads `VIRTUAL_ENV`; Python accepts an explicit path or uses the
    running interpreter's prefix.

    === "YAML"

        ```yaml
        cfg:
          runtime: config/runtime.toml
          venv_home: {$env: VIRTUAL_ENV}
        ```

    === "Python"

        ```python
        workflow = build(os.environ.get("SBI_RUNTIME"))
        ```

    See [YAML configuration values](https://ejb90.github.io/common-workflows/examples/yaml/#configuration-values)
    and [staging with globs and permissions](https://ejb90.github.io/common-workflows/guides/files/#stage-matching-files-and-set-copy-metadata).

??? note "The bubble workflow"

    YAML declares `workflows.bubble`; Python builds `Workflow(name="bubble", ...)`.
    Each case runs **prepare → solve → analyse**. A downstream `producer` input
    declares the dependency and stages that task's verified output.

    === "YAML"

        ```yaml
        # Task names shown here. The task contracts below supply the remaining fields.
        workflows:
          bubble:
            tasks:
              - name: prepare
              - name: solve
              - name: analyse
        ```

    === "Python"

        ```python
        wf = Workflow(name="bubble", tasks=[task_build, task_simulate, task_analyse])
        ```

    See [steps, tasks and workflows](https://ejb90.github.io/common-workflows/concepts/workflows/)
    and [passing files between tasks](https://ejb90.github.io/common-workflows/guides/files/#pass-a-result-to-another-task).

??? note "Prepare — generate mesh and solver inputs"

    Reads grid parameters or model metadata and writes `inputs/` with the mesh, solver files, settings and provenance. YAML reuses script anchors; Python's `helpers()` stages the same files and `commands()` activates the environment.

    === "YAML"

        ```yaml
        - name: prepare
          inputs:
            - &scripts {source: "scripts/*.py", glob: true, destination: scripts, permissions: "0644"}
            - &support {source: "scripts/support/*.py", glob: true, destination: scripts/support, permissions: "0644"}
            - {source: config/physics.toml, destination: physics.toml}
            - {source: '{{ cfg.runtime }}', destination: runtime.toml}
          commands:
            - 'source {{ cfg.venv_home | shquote }}/bin/activate'
            - python scripts/prepare_case.py --from-workflow
          outputs: [{path: inputs, kind: directory}]
          archive: backup
        ```

    === "Python"

        ```python
        task_build = Task(
            name="prepare",
            inputs=helpers(),
            commands=commands("python scripts/prepare_case.py --from-workflow"),
            outputs=[Output(path="inputs", kind="directory")],
            archive=archive,
        )
        ```

    See [tasks and attempts](https://ejb90.github.io/common-workflows/concepts/tasks/).

??? note "Solve — run UCNS3D"

    Stages verified `inputs/` from prepare. The wrapper checks process status and snapshot coverage before writing `raw/` with copied inputs, solver fields, logs and completion inventory.

    === "YAML"

        ```yaml
        - name: solve
          inputs:
            - *scripts
            - *support
            - {source: config/physics.toml, destination: physics.toml}
            - {source: '{{ cfg.runtime }}', destination: runtime.toml}
            - {producer: bubble/prepare, source: inputs, destination: inputs}
          commands:
            - 'source {{ cfg.venv_home | shquote }}/bin/activate'
            - python scripts/run_ucns3d.py
          outputs: [{path: raw, kind: directory}]
          archive: backup
        ```

    === "Python"

        ```python
        task_simulate = Task(
            name="solve",
            inputs=[
                *helpers(),
                Input(producer="bubble/prepare", source="inputs", destination="inputs"),
            ],
            commands=commands("python scripts/run_ucns3d.py"),
            outputs=[Output(path="raw", kind="directory")],
            archive=archive,
        )
        ```

    See [passing files between tasks](https://ejb90.github.io/common-workflows/guides/files/#pass-a-result-to-another-task).

??? note "Analyse — reduce fields and write QA artifacts"

    Stages verified `raw/` from solve and writes reduced histories, a QA bundle, case summary and HTML report.

    === "YAML"

        ```yaml
        - name: analyse
          inputs:
            - *scripts
            - *support
            - {source: config/physics.toml, destination: physics.toml}
            - {source: '{{ cfg.runtime }}', destination: runtime.toml}
            - {producer: bubble/solve, source: raw, destination: raw}
          commands:
            - 'source {{ cfg.venv_home | shquote }}/bin/activate'
            - python scripts/analyse.py
          outputs:
            - {path: analysis, kind: directory}
            - {path: qa, kind: directory}
            - {path: summary.json}
            - {path: report.html}
          archive: backup
          result:  # See Published results below.
            name: sbi-analysis
            include_inputs: false
            artifacts: {analysis: analysis, qa: qa}
        ```

    === "Python"

        ```python
        task_analyse = Task(
            name="analyse",
            inputs=[
                *helpers(),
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
            result=result,  # See Published results below.
        )
        ```

    See [declaring outputs](https://ejb90.github.io/common-workflows/concepts/outputs/).

??? note "Archive profile"

    All tasks use the `backup` profile. It archives verified outputs by run,
    step and attempt. Both specifications include declared `inputs/`, `raw/`,
    `analysis/`, `qa/` and top-level JSON and HTML outputs. Directory matches
    include descendants; exclusions take precedence. Both omit Python caches
    and bytecode.

    YAML excludes `**/*.vtu`; Python excludes `qa/**/*.html` and retains VTU
    files. These filters apply only to the archive copy. The analyse task stages
    verified `raw/` from solve and can read the VTU snapshots in YAML runs.
    Archive publication is part of task verification; publication failure fails
    the task.

    === "YAML"

        ```yaml
        archives:
          backup:
            destination: archives
            include: [inputs, raw, analysis, qa, "*.json", "*.html"]
            exclude: ["**/__pycache__", "**/*.pyc", "**/*.vtu"]
        ```

    === "Python"

        ```python
        archive = Archive(
            name="backup",
            destination=BASE / "archives",
            include=["inputs", "raw", "analysis", "qa", "*.json", "*.html"],
            exclude=["qa/**/*.html", "**/__pycache__", "**/*.pyc"],
        )
        ```

    See [archives](https://ejb90.github.io/common-workflows/concepts/archives/)
    and [archive include and exclude patterns](https://ejb90.github.io/common-workflows/guides/files/#filter-outputs-with-glob-patterns).

??? note "Published results"

    The analyse task publishes `sbi-analysis` to `results/`. The `artifacts`
    mapping includes `analysis/` and `qa/`; `include_inputs: false` excludes
    staged inputs. The QA collector reads these bundles after all cases succeed.

    === "YAML"

        ```yaml
        result:
          name: sbi-analysis
          include_inputs: false
          artifacts: {analysis: analysis, qa: qa}
        ```

    === "Python"

        ```python
        result = Result(
            name="sbi-analysis",
            include_inputs=False,
            artifacts={"analysis": "analysis", "qa": "qa"},
        )
        ```

    See [choosing what to publish](https://ejb90.github.io/common-workflows/concepts/results/#choose-what-to-publish)
    and [collecting the UCNS3D results](qa.md).

??? note "Parameter grid"

    Campaign `sbi` expands the `bubble` workflow over helium and krypton at
    radii 0.25, 0.5 and 0.75 mm. Preparation reads `CW_PARAM_MATERIAL` and
    `CW_PARAM_RADIUS_MM`. Cases use numbered addresses such as
    `sbi/case-1/prepare`; `max_parallel: 2` allows two concurrent cases.

    === "YAML"

        ```yaml
        parameter_space:
          name: sbi
          template: bubble
          max_parallel: 2
          result_store: results
          axes:
            material: {values: [helium, krypton]}
            radius_mm: {values: [0.25, 0.5, 0.75]}
        ```

    === "Python"

        ```python
        ps = ParameterSpace(
            name="sbi",
            template=wf,
            max_parallel=2,
            result_store=BASE / "results",
            axes={
                "material": Parametrisation(values=["helium", "krypton"]),
                "radius_mm": Parametrisation(values=[0.25, 0.5, 0.75]),
            },
        )
        ```

    See [parameter grids](https://ejb90.github.io/common-workflows/concepts/parameter-spaces/)
    and the [parameter grid example](https://ejb90.github.io/common-workflows/examples/cookbook/grid/).

??? note "Model suite"

    The YAML `suite` mapping and Python `Suite` constructor use six definitions
    under `models/`. Replace the active `parameter_space` root with `suite` in
    YAML, or enable the Python block that wraps `workflow.template` in `Suite`.
    The suite uses the same workflow, concurrency limit and result store.
    Preparation reads `model.yaml` from `CW_MODEL_INPUTS` and copies it to
    `inputs/model.yaml`. Model names appear in task addresses such as
    `sbi/he_0.25/prepare`.

    === "YAML"

        ```yaml
        suite:
          name: sbi
          workflow: bubble
          directories: [models]
          max_parallel: 2
          result_store: results
        ```

    === "Python"

        ```python
        from common_workflows import Suite

        workflow = Suite(
            name="sbi",
            workflow=workflow.template,
            directories=[BASE / "models"],
            max_parallel=2,
            result_store=workflow.result_store,
        )
        ```

    See [model suites](https://ejb90.github.io/common-workflows/concepts/suites/)
    and [passing files between model tasks](https://ejb90.github.io/common-workflows/examples/cookbook/suites/pipeline/).

??? note "Scheduling and recovery"

    The base specification runs locally. `config/slurm.yaml` adds a `compute`
    scheduler attached to `parameter_space`; set the site account and partition.
    For a model suite, attach the scheduler under `suite`. The overlay gives
    each task the same allocation and sets `array: false`.

    Use `common-workflows diagnose RUN_DIRECTORY` to inspect attempts and
    `common-workflows resume RUN_DIRECTORY --jobs 2` to continue a paused run.
    See the [example README](https://github.com/ejb90/common-tools/tree/main/examples/ucns3d-single-bubble#synthetic-integration-run)
    for preview and run commands.

    ```yaml
    # Excerpt from config/slurm.yaml
    schedulers:
      compute:
        backend: slurm
        account: CHANGE_ME
        partition: CHANGE_ME
        array: false
    parameter_space:
      scheduler: compute
    ```

    See [schedulers](https://ejb90.github.io/common-workflows/concepts/schedulers/),
    [diagnose](https://ejb90.github.io/common-workflows/reference/cli/inspect/#diagnose)
    and the [recovery guide](https://ejb90.github.io/common-workflows/guides/recovery/).

    Preview the Slurm overlay, then diagnose or resume the run.

    ```bash
    uv run --locked common-workflows conduct --spec workflow.yaml --spec config/slurm.yaml --dry-run
    uv run --locked common-workflows diagnose runs/yaml-smoke
    uv run --locked common-workflows resume runs/yaml-smoke --jobs 2
    ```

[Next, the common-analysis interface](analysis.md)
