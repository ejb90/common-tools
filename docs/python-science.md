# Scientific Python

Use a small calculation with a known answer to check a solver output or material definition before applying the same analysis to a campaign.

## Numerical work

| Library | Example | Practical limit |
| --- | --- | --- |
| [NumPy](https://numpy.org/doc/stable/user/basics.broadcasting.html) | Multiply a density array shaped `(time, cell)` by fixed cell volumes shaped `(cell,)`, then sum over cells to get mass at each time. | Broadcasting reuses the volume vector, but the product can still be as large as the density history. Process long histories in blocks. |
| [SciPy](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html) | Build an independent reference for a cooling model with `solve_ivp`. Sample it at the solver's output times using `t_eval`. | Output times do not control internal step size. Check convergence as you tighten tolerances and consider Radau or BDF for stiff systems. |

## Units and material properties

| Library | Example | Practical limit |
| --- | --- | --- |
| [Pint](https://pint.readthedocs.io/en/stable/getting/tutorial.html) | Convert input densities and mesh volumes to a consistent unit system and check the dimensions of derived quantities. | A numeric array loses its unit when you take `.magnitude`. Record the unit in the output schema. |
| [periodictable](https://periodictable.readthedocs.io/en/latest/guide/using.html) | Look up the atomic mass of natural nickel with `pt.Ni.mass` or a specific isotope with `pt.Ni[58].mass` after `import periodictable as pt`. | The natural average may differ from your sample. Record the composition and whether fractions are by atom count or mass. |

### Check total mass across two outputs

For a fixed mesh with two cells, density is stored in grams per cubic centimetre and cell volumes in cubic millimetres. Both outputs should give **0.003 kg**.

```python
import numpy as np
from pint import UnitRegistry

units = UnitRegistry()
density = np.array([[1.0, 1.0], [1.2, 0.9]]) * units.g / units.cm**3
volume = np.array([1000, 2000]) * units.mm**3
mass = (density * volume).sum(axis=1).to("kg")
print(mass)
```

For a moving mesh, use volumes from the same timestep as the densities. For an open domain, compare the mass change with the integrated net inflow and any internal sources.

## Packages on PyPI

[numpy](https://pypi.org/project/numpy/) · [scipy](https://pypi.org/project/scipy/) · [pint](https://pypi.org/project/pint/) · [periodictable](https://pypi.org/project/periodictable/)
