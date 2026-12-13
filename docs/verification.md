# Numerical verification

Start with a case whose answer you can calculate independently. Verification checks how accurately the implementation solves the chosen equations. Validation asks how well those equations represent experimental observations.

## Check a diffusion solver

Consider the dimensionless heat equation `u_t = u_xx` on `0 ≤ x ≤ 1`. Fix both ends at zero and initialise `u(x, 0) = sin(πx)`. The exact solution is `u(x, t) = exp(-π²t) sin(πx)`. The decaying amplitude makes sign mistakes easy to spot.

1. Run to the same physical time, for example `t = 0.05`, with 32, 64 and 128 equal intervals.
2. Compare the numerical field with the exact solution at matching positions. For a cell-average scheme, integrate the exact solution over each cell before comparing.
3. Record the maximum absolute error over the grid. Reduce the timestep and tighten iterative tolerances until those changes have little effect on the spatial error. Respect the scheme's stability limit on every mesh.
4. Estimate the observed order for each adjacent pair with `p = log₂(error_coarse / error_fine)`. This formula assumes a halving of the grid spacing and nonzero errors measured against the exact solution.

| Intervals | Illustrative maximum error | Observed order |
| ---: | ---: | ---: |
| 32 | 0.0004 | — |
| 64 | 0.0001 | 2.0 |
| 128 | 0.000025 | 2.0 |

These example numbers show the fourfold error reduction expected from a second-order method in its asymptotic range. If the order changes substantially between pairs, investigate the boundary treatment, timestep and solver residual before drawing conclusions. [NASA's grid convergence guide](https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html) also covers studies without an exact solution.

## Turn a small case into a regression check

- **Python** — Install [pytest from PyPI](https://pypi.org/project/pytest/). [Parametrize](https://docs.pytest.org/en/stable/how-to/parametrize.html) the mesh sizes and use [pytest.approx](https://docs.pytest.org/en/stable/reference/reference.html#pytest.approx) for scalar comparisons with explicit absolute and relative tolerances.
- **Rust** — Add [approx](https://docs.rs/approx/latest/approx/) with `cargo add --dev approx`. Use `assert_relative_eq!` with explicit `epsilon` and `max_relative` for floating-point quantities.

Set an absolute tolerance for values near zero and a relative tolerance for quantities with a meaningful scale. Derive the limits from the discretisation study and expected round-off. Record the units, mesh, timestep and rationale beside the check.

Keep a separate conservation case. For diffusion with insulated ends and no sources, the domain integral should stay constant. The fixed-temperature example above loses heat through its boundaries, so imposing the same check there would flag a correct solution.
