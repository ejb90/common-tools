# Python for simulation data

These libraries support simulation tables, meshes and multidimensional fields. The comparison notes data access patterns and memory limits.

## Tables and run histories

| Tool | Type | Use case | More links |
| --- | --- | --- | --- |
| [pandas](https://pandas.pydata.org/docs/user_guide/index.html) | <span class="tool-badge tool-python">Python library</span> | Clean, join, group and summarise CSV or Parquet tables that fit in memory. Use chunked reads or a lazy tool for larger datasets. | [10 minutes to pandas](https://pandas.pydata.org/docs/user_guide/10min.html) · [I/O tools](https://pandas.pydata.org/docs/user_guide/io.html) |
| [Polars](https://docs.pola.rs/api/python/stable/reference/api/polars.scan_parquet.html) | <span class="tool-badge tool-python">Python library</span> | Filter probe histories and group results by case with lazy scans that select needed columns. Reduce data before `collect()`, which materialises the result in memory. | [Lazy API](https://docs.pola.rs/user-guide/lazy/using/) |
| [PyArrow](https://arrow.apache.org/docs/python/dataset.html) | <span class="tool-badge tool-python">Python library</span> | Inspect a Parquet dataset's schema or process record batches. Carry partial sums, counts or maxima across batches when a run spans batches. | [Record batches](https://arrow.apache.org/docs/python/generated/pyarrow.dataset.Dataset.html#pyarrow.dataset.Dataset.to_batches) |
| [PySpark](https://spark.apache.org/docs/latest/api/python/getting_started/index.html) | <span class="tool-badge tool-distributed">Distributed data processing</span> | Process tables across a Spark cluster when the dataset or computation exceeds one machine. Spark DataFrames are lazy; actions trigger execution. | [DataFrame quickstart](https://spark.apache.org/docs/latest/api/python/getting_started/quickstart_df.html) · [Spark SQL and DataFrames](https://spark.apache.org/docs/latest/sql-programming-guide.html) |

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

| Tool | Type | Use case | More links |
| --- | --- | --- | --- |
| [h5py](https://docs.h5py.org/en/stable/high/dataset.html) | <span class="tool-badge tool-python">Python library</span> | Read selected regions of HDF5 arrays, such as `pressure[12, 5, :, :]` for one plane from `(time, z, y, x)` data. Check storage chunks because a small selection may decompress a larger chunk. | [Quick start](https://docs.h5py.org/en/stable/quick.html) |
| [meshio](https://pypi.org/project/meshio/) | <span class="tool-badge tool-mesh">Mesh I/O</span> | Read or write mesh formats such as VTU for conversion and downstream analysis. Check whether values are point or cell data after conversion. | [Project documentation](https://github.com/nschloe/meshio) |
| [xarray](https://docs.xarray.dev/en/stable/) | <span class="tool-badge tool-python">Python library</span> | Work with named dimensions and coordinates in NetCDF or Zarr. For larger-than-memory arrays, Dask is an optional lazy, chunked backend; align chunks with storage and compute only reduced results. | [Indexing](https://docs.xarray.dev/en/stable/user-guide/indexing.html) · [Dask integration](https://docs.xarray.dev/en/stable/user-guide/dask.html) |

!!! tip "Check the weighting"
On a nonuniform mesh, an unweighted cell mean gives small and large cells equal influence. For a volume average, weight by cell volume and verify field and weight alignment.

## Inspect Parquet from the terminal

The DuckDB CLI queries Parquet files directly with SQL. Use it to filter rows or summarise multiple files. `parqeye` provides interactive row and metadata browsing.

| Tool | Type | Use case | More links |
| --- | --- | --- | --- |
| [DuckDB CLI](https://duckdb.org/docs/current/clients/cli/overview) | <span class="tool-badge tool-cli">CLI query tool</span> | Query Parquet files from the terminal with SQL, filtering rows or summarising many files. Install from PyPI or use the standalone Linux binary. | [CLI commands](https://duckdb.org/docs/current/clients/cli/dot_commands) |
| [parqeye](https://pypi.org/project/parqeye/) | <span class="tool-badge tool-cli">CLI data viewer</span> | Browse Parquet rows, schema and metadata interactively without writing a query. | [Visualisation guide](visualisation.md) |

??? example "Install and query with DuckDB"

    Install the DuckDB CLI from PyPI, then query a file directly.

    ```bash
    pip install duckdb-cli
    duckdb -c "SELECT run_id, max(pressure_pa) AS peak_pa FROM 'histories/*.parquet' GROUP BY run_id ORDER BY run_id"
    ```

    DuckDB reads Parquet directly, so this query does not require a separate import step. Use a glob to query a collection of compatible files.
