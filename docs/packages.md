# Package managers and environments

Use **uv** for Python dependencies. For MPI solvers, check the cluster's supported compiler and MPI combinations before selecting libraries.

| Tool | Use case | What to record |
| --- | --- | --- |
| [uv](https://docs.astral.sh/uv/) | The dependencies are available as Python packages. Use [`uv sync --locked`](https://docs.astral.sh/uv/concepts/projects/sync/#checking-the-lockfile) to catch a stale lockfile. | Commit `pyproject.toml` and `uv.lock`. Record external libraries and drivers separately. |
| [Miniforge](https://conda-forge.org/download/) with conda-forge and [Conda](https://docs.conda.io/projects/conda/en/stable/user-guide/tasks/manage-environments.html) | An analysis environment needs Python and native tools such as GDAL from the same package channels. | Include channels in the environment file. For an exact rebuild, keep a lock or explicit package list for the target platform. |
| [Spack](https://spack.readthedocs.io/en/latest/environments.html) | You need to control build variants, such as HDF5 compiled with a particular MPI implementation. Budget time for builds. | Save `spack.yaml`, `spack.lock` and the site configuration for external dependencies. |
| [Lmod](https://lmod.readthedocs.io/en/latest/010_user.html) | The cluster already provides a suitable software stack. Lmod selects installed modules. | Save the output of `module list` in the job log. Module availability can change after site upgrades. |

A job can use site modules for the solver and a separate uv environment for plotting. This avoids installing another MPI stack for post-processing.
