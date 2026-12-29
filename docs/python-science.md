# Scientific Python

This page compares Python libraries for array calculations, differential equations, unit conversion and material properties, with notes on simulation-specific limits.

## Numerical work

| Library | Use case | Considerations |
| --- | --- | --- |
| [NumPy](https://numpy.org/doc/stable/user/basics.broadcasting.html) | Calculate derived quantities such as total mass from field arrays and mesh data. | Broadcasting reuses the volume vector, but the product can still be as large as the density history. Process long histories in blocks. |
| [SciPy](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html) | Build an independent time-dependent reference solution for comparison with solver output. | Output times do not control internal step size. Check convergence as you tighten tolerances and consider Radau or BDF for stiff systems. |

## Units and material properties

| Library | Use case | Considerations |
| --- | --- | --- |
| [Pint](https://pint.readthedocs.io/en/stable/getting/tutorial.html) | Convert simulation inputs and mesh quantities consistently, then check dimensions of derived quantities. | A numeric array loses its unit when you take `.magnitude`. Record the unit in the output schema. |
| [periodictable](https://periodictable.readthedocs.io/en/latest/guide/using.html) | Look up elemental and isotope properties when defining material composition. | The natural average may differ from your sample. Record the composition and whether fractions are by atom count or mass. |

??? example "Check total mass across two outputs"

    For a fixed two-cell mesh, density is in grams per cubic centimetre and volumes are in cubic millimetres. Both calculations should return **0.003 kg**.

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
