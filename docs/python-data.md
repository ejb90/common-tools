# Python for simulation data

These libraries support simulation tables, meshes and multidimensional fields. The comparison notes data access patterns and memory limits.

## Tables and run histories

| Library | Use case | Considerations |
| --- | --- | --- |
| [Polars](https://docs.pola.rs/api/python/stable/reference/api/polars.scan_parquet.html) | Filter probe histories and group results by case. A lazy scan lets the query select columns and skip irrelevant data during the read. | Calling `collect()` returns the result in memory. Reduce the data first. |
| [PyArrow](https://arrow.apache.org/docs/python/dataset.html) | Inspect a Parquet dataset's schema or pass record batches into your own analysis loop with `dataset.to_batches()`. | Each batch may contain only part of a run. Carry partial sums, counts or maxima across batches. |

??? example "Find the peak at one probe"

    Assume each Parquet row contains one pressure sample, with time in seconds and pressure in pascals. The query excludes the first 10 ms and returns each run's peak.

    ```python
    import polars as pl

    peaks = (
        pl.scan_parquet("histories/*.parquet")
        .filter((pl.col("probe") == "P3") & (pl.col("time_s") >= 0.010))
        .group_by("run_id")
        .agg(pl.col("pressure_pa").max().alias("peak_pa"))
        .sort("run_id")
        .collect()
    )
    ```

Compare returned IDs with the campaign manifest. Runs ending before 10 ms are excluded; runs ending shortly afterward may have missed the peak. Check final sample times before ranking cases.

## Arrays and fields

| Library | Use case | Considerations |
| --- | --- | --- |
| [h5py](https://docs.h5py.org/en/stable/high/dataset.html) | Read a small part of a solver's HDF5 file directly. For a dataset ordered as `(time, z, y, x)`, `pressure[12, 5, :, :]` reads one plane at one output time. | Inspect `pressure.chunks`. Even a single requested point can require decompressing an entire chunk. |
| [meshio](https://pypi.org/project/meshio/) | Read and write mesh formats such as VTU for conversion or downstream analysis. | Check whether values are attached to points or cells when converting formats. |
| [xarray](https://docs.xarray.dev/en/stable/) | Work with named dimensions and coordinates in NetCDF or Zarr. Use `ds.pressure.sel(time=0.1, method="nearest")` for a numeric time coordinate in seconds. | Check the selected time and set a tolerance if outputs have gaps. For larger-than-memory data, xarray can use Dask as an optional lazy, chunked backend; align its chunks with storage chunks and compute only the reduced result. |

!!! tip "Check the weighting"
On a nonuniform mesh, an unweighted cell mean gives small and large cells equal influence. For a volume average, weight by cell volume and verify field and weight alignment.

## Inspect Parquet from the terminal

The DuckDB CLI queries Parquet files directly with SQL. Use it to filter rows or summarise multiple files. `parqeye` provides interactive row and metadata browsing.

| Tool | Use case | Details |
| --- | --- | --- |
| [DuckDB CLI](https://duckdb.org/docs/current/clients/cli/overview) | Query Parquet files from the terminal with SQL, including filtering rows and summarising many files. | Install with PyPI or use the standalone Linux binary. |
| [parqeye](visualisation.md) | Browse Parquet rows, schema and metadata interactively in the terminal. | See the visualisation tools table for install options. |

??? example "Install and query with DuckDB"

    Install the DuckDB CLI from PyPI, then query a file directly.

    ```bash
    pip install duckdb-cli
    duckdb -c "SELECT run_id, max(pressure_pa) AS peak_pa FROM 'histories/*.parquet' GROUP BY run_id ORDER BY run_id"
    ```

    DuckDB reads Parquet directly, so this query does not require a separate import step. Use a glob to query a collection of compatible files.
