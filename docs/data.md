# Scientific data formats

Scientific simulations produce data at different scales, from small run manifests to large mesh fields and tables of results. Standard formats make it easier to inspect, analyse and share those outputs, while custom layouts may be needed for solver-specific data. The formats below describe common choices and their trade-offs.

??? info "JSON · Run settings and provenance"

    Use a [JSON](https://www.rfc-editor.org/info/rfc8259/) manifest to record a run ID, solver revision, input checksums and nested boundary conditions.

    **Pros** — Small manifests are easy to inspect and compare in Git. Objects and lists preserve the structure of a case.

    **Cons** — Large numeric arrays are expensive to parse. Standard JSON excludes NaN and infinity. Agree on how to record missing values and failed measurements.

??? info "CSV · A small table for a colleague"

    Send a [CSV](https://www.rfc-editor.org/info/rfc4180/) file with columns such as `time_s` and `pressure_Pa` when a collaborator wants to plot a single probe in a spreadsheet.

    **Pros** — A text editor is enough to inspect the first rows. Most analysis tools can import a rectangular table.

    **Cons** — Readers infer types and may turn case ID `0007` into `7`. Document the delimiter, units and missing-value convention.

??? info "Parquet · Metrics across many runs"

    Use [Apache Parquet](https://parquet.apache.org/docs/) for an ensemble summary when analysts frequently select a few metrics across many runs.

    **Pros** — Typed columns preserve the distinction between identifiers and measurements. Readers can skip unrequested columns.

    **Cons** — Opening thousands of tiny files can dominate a query. Batch small results together and decide how to handle schema changes across solver versions.

??? info "HDF5 · Mesh coordinates and field arrays in one file"

    Store mesh coordinates once and group field arrays by variable in [HDF5](https://docs.h5py.org/en/stable/mpi.html).

    **Pros** — One file can hold related arrays, groups and attributes. Parallel HDF5 supports writing a shared file from MPI ranks.

    **Cons** — Parallel writes through h5py require MPI support in both h5py and HDF5. A custom layout needs a description of mesh connectivity and field locations for visualisation tools.

??? info "NetCDF · Gridded fields with named coordinates"

    Use [NetCDF](https://docs.unidata.ucar.edu/netcdf-c/current/) to exchange temperature fields indexed by time, altitude, latitude and longitude.

    **Pros** — Named dimensions and coordinate variables help readers interpret axes and reuse grids across variables.

    **Cons** — Teams still need to agree on units, coordinate conventions and missing values. Check that the receiving software supports the chosen NetCDF variant.

??? info "Zarr · Array subsets on object storage"

    Use [Zarr](https://zarr.readthedocs.io/en/stable/) when collaborators need selected regions of a large array on object storage.

    **Pros** — Readers can retrieve and decompress just the chunks that overlap a requested region.

    **Cons** — Many small chunks can put pressure on shared filesystem metadata services. Large chunks can make a single probe read expensive.

??? info "ADIOS2 · MPI output for live analysis"

    Consider [ADIOS2](https://adios2.readthedocs.io/en/latest/) when an MPI solver needs to feed a live analysis process. It is an I/O library with a choice of file formats and streaming engines.

    **Pros** — A solver can use the same programming model for file output and streaming.

    **Cons** — Both writer and reader need integration work. For streaming, decide whether the solver can wait if analysis falls behind.

??? info "VTU · Unstructured meshes with point or cell fields"

    Use a [VTK XML unstructured grid](https://docs.vtk.org/en/latest/vtk_file_formats/vtkxml_file_format.html) to share mesh connectivity and fields. [Read a VTU file in Python](visualisation.md) before exporting a full series.

    **Pros** — A viewer can distinguish cell values from point values without a separate description of the mesh.

    **Cons** — A sequence of standalone files can duplicate a fixed mesh. Keep a time index because file numbers alone may hide variable timesteps.

## Choosing a chunk shape

For a field indexed by `(time, z, y, x)`, compare reading one full timestep with reading one probe over all timesteps. A layout that serves the first request efficiently may read a whole spatial block for each probe value. If probes dominate the analysis, consider saving their histories separately.
