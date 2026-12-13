# Visualisation

Start with the question you want to answer. To investigate a pressure spike, find the run in a table, plot the probe history, then inspect a slice of the field at the same physical time.

| Task | Try |
| --- | --- |
| Inspect a Parquet or CSV file locally | [Tad](https://www.tadviewer.com/) |
| Explore a mesh and apply filters interactively | [ParaView](https://docs.paraview.org/en/latest/UsersGuide/index.html) |
| Inspect a field with a site or solver specific reader | [VisIt](https://visit-sphinx-github-user-manual.readthedocs.io/en/develop/) |
| Repeat the same mesh operation across cases in Python | [PyVista](https://docs.pyvista.org/) |
| Produce a figure for a report | [Matplotlib](https://matplotlib.org/stable/users/explain/quick_start.html) |
| Explore curves with zoom and hover labels | [Plotly](https://plotly.com/python/) |

## Tables and histories

**Tad** opens Parquet files on your computer. Filter to successful runs, group by mesh resolution and sort by peak pressure. If a comparison becomes part of a regression check, record the filters and aggregation in a script so colleagues can reproduce it.

**Matplotlib** works well for a fixed set of labelled axes. Plot a reference trace and a candidate trace above a panel showing their difference. Check the time samples align before subtracting.

**Plotly** is useful when reviewers need to zoom into a transient and identify individual runs by hovering. For a large ensemble, show a summary band and a few selected traces to keep browser interaction responsive.

## Meshes and fields

Choose between **ParaView** and **VisIt** by opening a representative output with the versions available on your cluster. Check that the reader recognises timesteps, mesh blocks and whether values live on cells or points. A generic HDF5 file may need a reader or a description of its mesh layout.

- In **ParaView**, apply a Slice filter through the probe and colour by pressure. Save the pipeline state to repeat the view on a second case.
- In **VisIt**, create a Pseudocolor plot and add a Slice operator. The [VisIt basics tutorial](https://visit-sphinx-github-user-manual.readthedocs.io/en/v3.2.2/tutorials/VisIt_Basics.html) walks through the controls.
- In **PyVista**, script the slice origin, normal, camera position and colour limits to render comparable images for a parameter sweep. Check offscreen rendering on one compute node before submitting the full batch.

For large fields, consult the site's remote visualisation guide before copying outputs to a laptop. Compare cases at the same physical time and keep colour limits fixed. An automatically rescaled colour map can make a decaying peak look constant.
