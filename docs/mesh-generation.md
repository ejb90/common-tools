# Mesh generation and quality

This page covers creating a mesh for a numerical solver and checking that its geometry, tags and elements are suitable for the calculation. A mesh file that opens successfully may still have missing boundary groups, unsuitable elements or inadequate resolution. For viewing and processing existing mesh fields, see [Visualisation](visualisation.md); for error studies across resolutions, see [Numerical verification](verification.md).

## Build a mesh that matches the model

[Gmsh](https://gmsh.info/doc/texinfo/) is a geometry and mesh generation tool with a scripting language and command-line interface. A reproducible mesh workflow should:

- define geometry and units clearly;
- assign physical groups to regions, boundaries and interfaces used by the solver;
- set mesh sizes where gradients, thin features or boundary layers need resolution;
- export a format and element types supported by the solver;
- retain the geometry script, Gmsh version, meshing options and generated mesh together.

Physical group names and dimensions must match the solver's input conventions. Do not assume that a mesh converter can recover groups that were never defined.

??? example "Create and export a tagged 2D mesh with Gmsh"

    Save as `plate.geo`. The physical groups label the surface and its four boundaries for solver input.

    ```geo
    SetFactory("Built-in");
    Point(1) = {0, 0, 0, 0.1};
    Point(2) = {1, 0, 0, 0.1};
    Point(3) = {1, 0.5, 0, 0.1};
    Point(4) = {0, 0.5, 0, 0.1};
    Line(1) = {1, 2};
    Line(2) = {2, 3};
    Line(3) = {3, 4};
    Line(4) = {4, 1};
    Curve Loop(1) = {1, 2, 3, 4};
    Plane Surface(1) = {1};
    Physical Curve("bottom") = {1};
    Physical Curve("right") = {2};
    Physical Curve("top") = {3};
    Physical Curve("left") = {4};
    Physical Surface("domain") = {1};
    ```

    Generate a 2D mesh with `gmsh plate.geo -2 -format msh4 -o plate.msh`. Confirm that the solver accepts MSH 4. If it requires another format, select that format explicitly and inspect the converted physical groups.

## Check mesh quality and resolution

Check the mesh before a production run:

- **Geometry and groups:** confirm dimensions, units, region coverage, boundary labels and interfaces against the solver setup.
- **Connectivity:** look for duplicate or isolated nodes, holes, disconnected regions and invalid elements.
- **Element quality:** inspect skewness, aspect ratio, Jacobian or solver-specific metrics. Use the solver's criteria; a single universal threshold does not apply to every method or element type.
- **Resolution:** resolve the smallest relevant geometric features and expected solution gradients. Refine where needed, then compare key outputs across mesh levels as described in [numerical verification](verification.md).
- **Cost:** record element counts and estimate memory, runtime and output size before scaling a mesh study.

Use the [Gmsh reference manual](https://gmsh.info/doc/texinfo/) for geometry, physical groups, size fields and mesh inspection. [meshio](https://pypi.org/project/meshio/) can read and convert many mesh formats, but it is a mesh I/O library rather than a mesh generator; see [Python data tools](python-data.md).
