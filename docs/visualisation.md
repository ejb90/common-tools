# Visualisation

Start with the question you want to answer. To investigate a pressure spike, find the run in a table, plot the probe history, then inspect a slice of the field at the same physical time.

| Task | Try |
| --- | --- |
| Inspect a Parquet or CSV file locally | [Tad](https://www.tadviewer.com/) |
| Compare probe histories in a local browser | [Streamlit](https://docs.streamlit.io/develop/api-reference/charts/st.line_chart) |
| Inspect VTU mesh blocks and arrays in Python | [meshio](https://pypi.org/project/meshio/) |
| Explore a mesh and apply filters interactively | [ParaView](https://docs.paraview.org/en/latest/UsersGuide/index.html) |
| Inspect a field with a site or solver specific reader | [VisIt](https://visit-sphinx-github-user-manual.readthedocs.io/en/develop/) |
| Repeat the same mesh operation across cases in Python | [PyVista](https://docs.pyvista.org/) |
| Produce a figure for a report | [Matplotlib](https://matplotlib.org/stable/users/explain/quick_start.html) |
| Explore curves with zoom and hover labels | [Plotly](https://plotly.com/python/) |

## Tables and histories

**Tad** opens Parquet files on your computer. Filter to successful runs, group by mesh resolution and sort by peak pressure. If a comparison becomes part of a regression check, record the filters and aggregation in a script so colleagues can reproduce it.

**Matplotlib** works well for a fixed set of labelled axes. Plot a reference trace and a candidate trace above a panel showing their difference. Check the time samples align before subtracting.

**Plotly** is useful when reviewers need to zoom into a transient and identify individual runs by hovering. For a large ensemble, show a summary band and a few selected traces to keep browser interaction responsive.

### Plot a pressure trace on Linux

The Python packages in these examples are free and open source. Run the commands in a virtual environment. Both plotting examples use a small `probes.csv` with one row per output time, sorted by time.

```csv
time_s,P1_pa,P2_pa
0.000,101325,101325
0.001,104200,101700
0.002,102000,103500
```

??? example "Matplotlib · save a figure from a batch job"

    Install [Matplotlib](https://pypi.org/project/matplotlib/) and [pandas](https://pypi.org/project/pandas/) with `python -m pip install matplotlib pandas`. Save this as `plot.py`.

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

    Run `MPLBACKEND=Agg python plot.py` on a node without a display. Change the [output filename](https://matplotlib.org/stable/api/_as_gen/matplotlib.figure.Figure.savefig.html) to `pressure.pdf` for a vector figure.

??? example "Streamlit · switch probes in a local dashboard"

    Install [Streamlit](https://pypi.org/project/streamlit/) and pandas with `python -m pip install streamlit pandas`. Save this as `app.py` alongside the CSV.

    ```python
    import pandas as pd
    import streamlit as st

    data = pd.read_csv("probes.csv")
    probe = st.selectbox("Pressure probe (Pa)", ["P1_pa", "P2_pa"])
    st.line_chart(data, x="time_s", y=probe)
    ```

    From that directory, run the following command and open <http://127.0.0.1:8501/> on the same computer. No hosting account is required.

    ```bash
    python -m streamlit run app.py --server.address 127.0.0.1 --server.port 8501
    ```

    Switching probes reruns the script. For large cases, extract a small history table once so that every interaction avoids rereading full fields.

## Meshes and fields

Choose between **ParaView** and **VisIt** by opening a representative output with the versions available on your cluster. Check that the reader recognises timesteps, mesh blocks and whether values live on cells or points. A generic HDF5 file may need a reader or a description of its mesh layout.

- In **ParaView**, apply a Slice filter through the probe and colour by pressure. Save the pipeline state to repeat the view on a second case.
- In **VisIt**, create a Pseudocolor plot and add a Slice operator. The [VisIt basics tutorial](https://visit-sphinx-github-user-manual.readthedocs.io/en/v3.2.2/tutorials/VisIt_Basics.html) walks through the controls.
- In **PyVista**, script the slice origin, normal, camera position and colour limits to render comparable images for a parameter sweep. Check offscreen rendering on one compute node before submitting the full batch.

For large fields, consult the site's remote visualisation guide before copying outputs to a laptop. Compare cases at the same physical time and keep colour limits fixed. An automatically rescaled colour map can make a decaying peak look constant.

### Inspect a VTU file in Python

A `.vtu` file stores a VTK unstructured grid. Use [meshio](https://pypi.org/project/meshio/) to inspect the cells and array names before plotting. Install [PyVista](https://pypi.org/project/pyvista/) as well if you want an interactive view.

```bash
python -m pip install meshio pyvista
```

```python
import meshio

mesh = meshio.read("step_0042.vtu")
print("Points", mesh.points.shape)
for block in mesh.cells:
    print(block.type, len(block.data))
print("Point arrays", list(mesh.point_data))
print("Cell arrays", list(mesh.cell_data))
```

On a workstation with a graphical display, append the following to [convert the mesh to a PyVista grid](https://docs.pyvista.org/api/utilities/_autosummary/pyvista.from_meshio.html). This example assumes a scalar cell array named `pressure` in pascals. Substitute the name and units from your solver. For point values, use `preference="point"`.

```python
import pyvista as pv

grid = pv.from_meshio(mesh)
grid.plot(
    scalars="pressure",
    preference="cell",
    scalar_bar_args={"title": "Pressure (Pa)"},
)
```

For a large file, use `pv.read("step_0042.vtu")` directly to avoid keeping both mesh representations in memory.

## Packages on PyPI

[meshio](https://pypi.org/project/meshio/) · [pyvista](https://pypi.org/project/pyvista/) · [matplotlib](https://pypi.org/project/matplotlib/) · [pandas](https://pypi.org/project/pandas/) · [streamlit](https://pypi.org/project/streamlit/) · [plotly](https://pypi.org/project/plotly/)
