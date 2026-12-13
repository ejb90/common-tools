# Reproducing a simulation

Keep a small reference case alongside the production campaign. Choose a case that exercises the same solver options and finishes within a short allocation. Write down the expected result before you change machines.

## Record what affects the answer

| Keep with the case | Example |
| --- | --- |
| Source and build | Git commit, any uncommitted patch, compiler flags, dependency lockfile and container recipe |
| Inputs | Mesh, material tables, initial and boundary conditions, random seed and checksums |
| Execution | Submission script, working directory, loaded modules, rank and thread counts, hardware, MPI and driver versions |
| Acceptance check | Final simulated time, conserved mass, peak pressure at a named probe, units and tolerances |

Save the exact input files after any templating. A sweep generator and its parameter list may depend on external files that change between runs.

## Package a Linux environment

Use [Docker Engine on Linux](https://docs.docker.com/engine/install/) on a workstation where you can build images. Keep the Dockerfile in version control, [pin the base image by digest](https://docs.docker.com/build/building/best-practices/) and record the published solver image digest. Keep a copy of the image if the registry has a retention policy.

The examples assume a serial executable called `solver` in the image, a local `inputs/case.toml` and an `IMAGE` variable containing the full registry reference including `@sha256:…`. Adapt the solver arguments to your code. Use an absolute path for any additional inputs inside the container, such as `/inputs/mesh.h5`.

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

Where the site supports [Apptainer](https://apptainer.org/docs/user/latest/docker_and_oci.html), pull the image once on a permitted networked host with the target architecture. Transfer the resulting SIF file and checksum to the cluster with the case.

```bash
apptainer pull solver.sif "docker://${IMAGE:?Set IMAGE to the solver image digest}"
sha256sum solver.sif > solver.sif.sha256
```

Inside a compute allocation, run the same case with [explicit mounts](https://apptainer.org/docs/user/latest/bind_paths_and_mounts.html) and a [clean environment](https://apptainer.org/docs/user/latest/environment_and_metadata.html).

```bash
sha256sum --check solver.sif.sha256 || exit 1
mkdir results-cluster
apptainer exec --cleanenv \
  --bind "$PWD/inputs:/inputs:ro,$PWD/results-cluster:/results" \
  solver.sif solver /inputs/case.toml --output /results
```

For MPI or GPU runs, follow the site's launcher and driver guidance. Record any host libraries and environment variables that must reach the container.

## Compare the results

Check that both runs reached the target time. Compare the same probe at matching physical times using a criterion such as `abs(actual - reference) <= atol + rtol * abs(reference)`. Choose the absolute tolerance in the units of the quantity and justify both tolerances from the numerical behaviour of the solver. Parallel reductions can change rounding even with identical input files.

[Archive the case](archiving.md) with the comparison output and [verification tolerances](verification.md).
