# Visualisation

This page compares tools for inspecting tables, plotting histories and viewing or processing mesh fields.

| Use case | Tool | What it does |
| --- | --- | --- |
| Browse Parquet rows, schema and metadata in a terminal | [parqeye](https://pypi.org/project/parqeye/) | Interactive inspection of tabular data without writing a query. |
| Inspect a Parquet or CSV file locally | [Tad](https://www.tadviewer.com/) | Open and filter a table in a desktop viewer. |
| Compare probe histories in a local browser | [Streamlit](https://docs.streamlit.io/develop/api-reference/charts/st.line_chart) | Build a small interactive dashboard around selected histories. |
| Explore a mesh and apply filters interactively | [ParaView](https://docs.paraview.org/en/latest/UsersGuide/index.html) | Desktop viewer for mesh fields, slices and repeatable pipelines. |
| Inspect a field with a site or solver specific reader | [VisIt](https://visit-sphinx-github-user-manual.readthedocs.io/en/develop/) | Desktop viewer with readers provided by a site or solver. |
| Process, filter and render mesh fields in Python | [PyVista](https://docs.pyvista.org/) | Script mesh operations and render comparable views. |
| Produce a figure for a report | [Matplotlib](https://matplotlib.org/stable/users/explain/quick_start.html) | Create fixed, labelled plots for papers and reports. |
| Explore curves with zoom and hover labels | [Plotly](https://plotly.com/python/) | Create interactive plots for transient histories. |

## Tables and histories

**Tad** opens local Parquet files for filtering, grouping and sorting. Record filters and aggregations in a script when they form part of a regression check.

Use **Matplotlib** for fixed, labelled axes. Plot reference and candidate traces with their difference; align time samples before subtraction.

Use **Plotly** for zoomable transients and hover labels. For large ensembles, show a summary band and selected traces to preserve browser responsiveness.

The examples use a `probes.csv` file with one time-ordered row per output time. Install packages in a virtual environment.

??? example "Sample probe CSV"

    ```csv
    time_s,P1_pa,P2_pa
    0.000,101325,101325
    0.001,104200,101700
    0.002,102000,103500
    ```

??? example "Matplotlib · save a figure from a batch job"

    Install [Matplotlib](https://pypi.org/project/matplotlib/) and [pandas](https://pypi.org/project/pandas/) with `python -m pip install matplotlib pandas`. Save as `plot.py`.

    ```python
    import matplotlib.pyplot as plt
    import pandas as pd

    data = pd.read_csv("probes.csv")
    fig, ax = plt.subplots(layout="constrained")
    for probe in ["P1_pa", "P2_pa"]:
        ax.plot(data.time_s * 1000, data[probe] / 1000, label=probe.split("_")[0])
    ax.set(xlabel="Time (ms)", ylabel="Pressure (kPa)")
    ax.legend()
    fig.savefig("pressure.png", dpi=200)
    ```

    Run `MPLBACKEND=Agg python plot.py` without a display. Set the [output filename](https://matplotlib.org/stable/api/_as_gen/matplotlib.figure.Figure.savefig.html) to `pressure.pdf` for vector output.

??? example "Streamlit · switch probes in a local dashboard"

    Install [Streamlit](https://pypi.org/project/streamlit/) and pandas with `python -m pip install streamlit pandas`. Save as `app.py` beside the CSV.

    ```python
    import pandas as pd
    import streamlit as st

    data = pd.read_csv("probes.csv")
    probe = st.selectbox("Pressure probe (Pa)", ["P1_pa", "P2_pa"])
    st.line_chart(data, x="time_s", y=probe)
    ```

    Run this command in that directory, then open <http://127.0.0.1:8501/> on the same computer.

    ```bash
    python -m streamlit run app.py --server.address 127.0.0.1 --server.port 8501
    ```

    Each probe selection reruns the script. For large cases, extract a history table once to avoid rereading full fields.

## Meshes and fields

Open representative output in **ParaView** and **VisIt** versions available on the cluster. Check timestep and mesh-block detection, and whether values are cell- or point-based. Generic HDF5 files may require a reader or mesh-layout description.

- In **ParaView**, apply a Slice filter through the probe and colour by pressure. Save the pipeline state to repeat the view on a second case.
- In **VisIt**, create a Pseudocolor plot and add a Slice operator. The [VisIt basics tutorial](https://visit-sphinx-github-user-manual.readthedocs.io/en/v3.2.2/tutorials/VisIt_Basics.html) walks through the controls.
- In **PyVista**, script the slice origin, normal, camera position and colour limits to render comparable images for a parameter sweep. Check offscreen rendering on one compute node before submitting the full batch.

For large fields, use the site's remote visualisation service where available. Compare cases at the same physical time with fixed colour limits; automatic rescaling can hide a decaying peak.

A `.vtu` file stores a VTK unstructured grid. [meshio](https://pypi.org/project/meshio/) reads and converts mesh files; [PyVista](https://docs.pyvista.org/) processes and renders them. See [Python data tools](python-data.md) for meshio details.

??? example "Install PyVista"

    ```bash
    python -m pip install pyvista
    ```

??? example "Read cell and point arrays with PyVista"

    ```python
    import pyvista as pv

    grid = pv.read("step_0042.vtu")
    print("Points", grid.n_points)
    print("Cells", grid.n_cells)
    print("Point arrays", list(grid.point_data))
    print("Cell arrays", list(grid.cell_data))
    ```

The rendering example assumes a cell array named `pressure` in pascals. Replace the name and units as needed. For point values, set `preference="point"`.

??? example "Render a pressure field with PyVista"

    ```python
    import pyvista as pv

    grid = pv.read("step_0042.vtu")
    grid.plot(
        scalars="pressure",
        preference="cell",
        scalar_bar_args={"title": "Pressure (Pa)"},
    )
    ```
