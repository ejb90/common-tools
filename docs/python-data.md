# Python for simulation data

Start with the question you want to answer. Finding the highest pressure in a thousand runs takes a different read pattern from extracting one slice of a 3D field.

## Tables and run histories

| Library | Reach for it when | Watch for |
| --- | --- | --- |
| [Polars](https://docs.pola.rs/api/python/stable/reference/api/polars.scan_parquet.html) | Filter probe histories and group results by case. A lazy scan lets the query select columns and skip irrelevant data during the read. | Calling `collect()` returns the result in memory. Reduce the data first. |
| [PyArrow](https://arrow.apache.org/docs/python/dataset.html) | Inspect a Parquet dataset's schema or pass record batches into your own analysis loop with `dataset.to_batches()`. | Each batch may contain only part of a run. Carry partial sums, counts or maxima across batches. |

### Find the peak at one probe

Suppose every Parquet row contains one pressure sample, with time in seconds and pressure in pascals. This query discards the first 10 ms and returns one row per matching run.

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

Compare the returned IDs with the campaign manifest. A run that stopped before 10 ms disappears from the result, and a run that stopped just after 10 ms could have missed the peak. Check the final sample time before ranking cases.

## Arrays and fields

| Library | Reach for it when | Watch for |
| --- | --- | --- |
| [h5py](https://docs.h5py.org/en/stable/high/dataset.html) | Read a small part of a solver's HDF5 file directly. For a dataset ordered as `(time, z, y, x)`, `pressure[12, 5, :, :]` reads one plane at one output time. | Inspect `pressure.chunks`. Even a single requested point can require decompressing an entire chunk. |
| [xarray with Dask](https://docs.xarray.dev/en/stable/user-guide/dask.html) | Work with named dimensions and coordinates in NetCDF or Zarr. Use `ds.pressure.sel(time=0.1, method="nearest")` for a numeric time coordinate in seconds. | Check the selected time and set a tolerance if outputs have gaps. For large fields, align Dask chunks with storage chunks and compute only the reduced result. |

!!! tip "Check the weighting"
    On a nonuniform mesh, a mean over cells gives small and large cells equal influence. For a volume average, use cell volumes as weights and check that the field and weights refer to the same cells.

## Packages on PyPI

[polars](https://pypi.org/project/polars/) · [pyarrow](https://pypi.org/project/pyarrow/) · [h5py](https://pypi.org/project/h5py/) · [xarray](https://pypi.org/project/xarray/) · [dask](https://pypi.org/project/dask/)
