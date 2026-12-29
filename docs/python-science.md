# Scientific Python

This page compares Python libraries for array calculations, differential equations, unit conversion and material properties, with notes on simulation-specific limits.

## Numerical work

| Tool | Type | Use case | More links |
| --- | --- | --- | --- |
| [NumPy](https://numpy.org/doc/stable/user/basics.broadcasting.html) | <span class="tool-badge tool-python">Python library</span> | Calculate derived quantities such as total mass from field arrays and mesh data. Broadcasting reuses the volume vector, but the product can still match the size of the density history; process long histories in blocks. | [NumPy quickstart](https://numpy.org/doc/stable/user/quickstart.html) |
| [SciPy](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html) | <span class="tool-badge tool-python">Python library</span> | Build an independent time-dependent reference solution. Output times do not set internal step size; check tolerance convergence and consider Radau or BDF for stiff systems. | [ODE solver guide](https://docs.scipy.org/doc/scipy/tutorial/integrate.html) |

## Symbolic mathematics

| Tool | Type | Use case | More links |
| --- | --- | --- | --- |
| [SymPy](https://docs.sympy.org/latest/tutorials/intro-tutorial/intro.html) | <span class="tool-badge tool-python">Python library</span> | Derive and simplify equations, differentiate or integrate expressions, solve algebraic systems, and generate numerical code. Use symbolic results to check derivations or construct reference solutions; evaluate the final calculation numerically when performance matters. | [Calculus](https://docs.sympy.org/latest/tutorials/intro-tutorial/calculus.html) · [Code generation](https://docs.sympy.org/latest/modules/codegen.html) |

## Units and material properties

| Tool | Type | Use case | More links |
| --- | --- | --- | --- |
| [Pint](https://pint.readthedocs.io/en/stable/getting/tutorial.html) | <span class="tool-badge tool-python">Python library</span> | Convert simulation inputs and mesh quantities consistently, then check dimensions. A numeric array loses its unit when taking `.magnitude`; record units in output schemas. | [NumPy support](https://pint.readthedocs.io/en/stable/user/numpy.html) |
| [periodictable](https://periodictable.readthedocs.io/en/latest/guide/using.html) | <span class="tool-badge tool-python">Python library</span> | Look up elemental and isotope properties for material composition. Record sample composition and whether fractions are by atom count or mass. | [Package reference](https://periodictable.readthedocs.io/en/latest/) |

## Geometry and graph analysis

| Tool | Type | Use case | More links |
| --- | --- | --- | --- |
| [Shapely](https://shapely.readthedocs.io/en/stable/) | <span class="tool-badge tool-geometry">Geometry library</span> | Construct and analyse planar geometry with operations such as intersections, buffers and distances. Useful for checking or preparing 2D profiles before meshing; it does not manage coordinate reference systems. | [User guide](https://shapely.readthedocs.io/en/stable/manual.html) · [Set operations](https://shapely.readthedocs.io/en/stable/set_operations.html) |
| [NetworkX](https://networkx.org/documentation/stable/) | <span class="tool-badge tool-graph">Graph library</span> | Represent network-like systems or mesh connectivity and analyse connected components, paths and centrality. Python graph objects can use substantial memory, so use a specialised sparse or distributed tool for very large graphs. | [Tutorial](https://networkx.org/documentation/stable/tutorial.html) · [Algorithms](https://networkx.org/documentation/stable/reference/algorithms/index.html) |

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
