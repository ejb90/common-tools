# Reproducing a simulation

Solver versions, build options, libraries, hardware and analysis choices can affect simulation results. This guide covers run records, environment recreation and cross-machine comparisons.

## Record what affects the answer

| Keep with the case | Example |
| --- | --- |
| Source and build | Git commit, any uncommitted patch, compiler flags, dependency lockfile and container recipe |
| Inputs | Mesh, material tables, initial and boundary conditions, random seed and checksums |
| Execution | Submission script, working directory, loaded modules, rank and thread counts, hardware, MPI and driver versions |
| Acceptance check | Final simulated time, conserved mass, peak pressure at a named probe, units and tolerances |

Save the resolved input files. Sweep generators and parameter lists may depend on external files that change over time.

Build images with [Docker Engine on Linux](https://docs.docker.com/engine/install/). Keep the Dockerfile in version control, [pin the base image by digest](https://docs.docker.com/build/building/best-practices/) and record the solver image digest. Retain a copy if the registry may remove images.

??? example "Run a solver in a Linux container"

    This example assumes a serial executable named `solver`, `inputs/case.toml` and `IMAGE` set to a full image reference with `@sha256:…`. Adapt solver arguments and use absolute paths for additional container inputs.

    ```bash
    mkdir results-local
    docker run --rm --user "$(id -u):$(id -g)" \
      --mount "type=bind,src=$PWD/inputs,dst=/inputs,readonly" \
      --mount "type=bind,src=$PWD/results-local,dst=/results" \
      --entrypoint solver "${IMAGE:?Set IMAGE to the solver image digest}" \
      /inputs/case.toml --output /results
    ```

The [Docker run options](https://docs.docker.com/engine/containers/run/) keep inputs read-only and write results as your Linux user.

## Run on a cluster with Apptainer

??? example "Pull an Apptainer image to the cluster"

    If the site supports [Apptainer](https://apptainer.org/docs/user/latest/docker_and_oci.html), pull the image on a permitted host with the target architecture. Transfer the SIF file and checksum with the case.

    ```bash
    apptainer pull solver.sif "docker://${IMAGE:?Set IMAGE to the solver image digest}"
    sha256sum solver.sif > solver.sif.sha256
    ```

??? example "Run the solver with Apptainer"

    Inside a compute allocation, run with [explicit mounts](https://apptainer.org/docs/user/latest/bind_paths_and_mounts.html) and a [clean environment](https://apptainer.org/docs/user/latest/environment_and_metadata.html).

    ```bash
    sha256sum --check solver.sif.sha256 || exit 1
    mkdir results-cluster
    apptainer exec --cleanenv \
      --bind "$PWD/inputs:/inputs:ro,$PWD/results-cluster:/results" \
      solver.sif solver /inputs/case.toml --output /results
    ```

For MPI or GPU runs, follow site launcher and driver guidance. Record required host libraries and environment variables.

## Compare the results

Verify both runs reached the target time. Compare the same probe at matching physical times with a criterion such as `abs(actual - reference) <= atol + rtol * abs(reference)`. Express absolute tolerance in the quantity's units and justify both tolerances from solver behaviour. Parallel reductions may change rounding with identical inputs.

[Archive the case](archiving.md) with the comparison output and [verification tolerances](verification.md).
