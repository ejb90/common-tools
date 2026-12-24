The input and mesh writers are adapted from Ellis's CFD9 repository, revision
b3bac43, `cases/generate_cases.py` and `meshing/make_channel_mesh.py`.
The solver input/mesh formats are retained. The case writer uses a package-local
import; the legacy CLI and site-specific batch script writer were removed.
No CFD9 checkout is required at runtime. The original source repository does
not declare a licence; no new licence is asserted for these adapted files.
