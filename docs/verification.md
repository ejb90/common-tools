# Numerical verification

Numerical verification measures how accurately a solver implements its equations. Validation assesses whether the equations represent the physical system. This page demonstrates a diffusion check and a regression test.

## Check a diffusion solver

For the dimensionless heat equation `u_t = u_xx` on `0 ≤ x ≤ 1`, set both boundaries to zero and initialise `u(x, 0) = sin(πx)`. The exact solution is `u(x, t) = exp(-π²t) sin(πx)`.

1. Run to the same physical time, such as `t = 0.05`, with 32, 64 and 128 equal intervals.
2. Compare the numerical field with the exact solution at matching positions. For a cell-average scheme, integrate the exact solution over each cell before comparing.
3. Record the maximum absolute error. Reduce timestep and iterative tolerances until they have little effect on spatial error. Respect the scheme's stability limit on each mesh.
4. Estimate observed order for each adjacent pair with `p = log₂(error_coarse / error_fine)`. This assumes halved grid spacing and nonzero errors against the exact solution.

| Intervals | Illustrative maximum error | Observed order |
| ---: | ---: | ---: |
| 32 | 0.0004 | — |
| 64 | 0.0001 | 2.0 |
| 128 | 0.000025 | 2.0 |

The values show the fourfold error reduction expected from a second-order method in its asymptotic range. If observed order changes substantially, inspect boundary treatment, timestep and solver residual. [NASA's grid convergence guide](https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html) covers studies without an exact solution.

## Turn a small case into a regression check

- **Python** — Install [pytest from PyPI](https://pypi.org/project/pytest/). [Parametrize](https://docs.pytest.org/en/stable/how-to/parametrize.html) the mesh sizes and use [pytest.approx](https://docs.pytest.org/en/stable/reference/reference.html#pytest.approx) for scalar comparisons with explicit absolute and relative tolerances.
- **Rust** — Add [approx](https://docs.rs/approx/latest/approx/) with `cargo add --dev approx`. Use `assert_relative_eq!` with explicit `epsilon` and `max_relative` for floating-point quantities.

Use absolute tolerance near zero and relative tolerance for scaled quantities. Derive limits from the discretisation study and expected round-off. Record units, mesh, timestep and rationale.

Use a separate conservation case. For diffusion with insulated ends and no sources, the domain integral should remain constant. The fixed-temperature case loses heat through its boundaries and should not use this check.
