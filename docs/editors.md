# Editors and IDEs

Choose the editor around where the code runs. For a Python reader, a local debugger and a small sample file may be enough. A solver tied to a cluster compiler often benefits from editing on a development host.

## PyCharm for Python analysis

1. Open the directory containing `pyproject.toml`. For a uv project with a committed lockfile, run `uv sync --locked`.
2. In the [Python interpreter settings](https://www.jetbrains.com/help/pycharm/configuring-python-interpreter.html), select the existing project environment. On Linux and macOS its interpreter is usually `.venv/bin/python`.
3. Select [pytest](https://www.jetbrains.com/help/pycharm/pytest.html) as the test runner. Debug a small reader test from the gutter and pause after the first read. Inspect the shape, dtype and units before loading a full run.

## VS Code for remote development

1. Check which hosts allow [Remote SSH](https://code.visualstudio.com/docs/remote/ssh). It installs a server on the remote machine. Confirm ordinary SSH works, then run **Remote-SSH: Connect to Host...** from the Command Palette.
2. Open the remote checkout and install the Python extension on the remote host. Use [Python: Select Interpreter](https://code.visualstudio.com/docs/python/environments) to choose the remote environment.
3. Keep large output trees outside the open workspace to reduce indexing. Submit simulations through the site scheduler. A remote editor session alone does not allocate compute nodes.

## RustRover for Rust solvers and readers

1. Open the Cargo workspace and check the [Rust toolchain](https://www.jetbrains.com/help/rust/rust-toolchain.html) against the project's `rust-toolchain.toml`, if present.
2. Add a [Cargo run configuration](https://www.jetbrains.com/help/rust/cargo-run-debug-configuration.html) with command `test` and the workspace root as the working directory. Debug a small case first.
3. For a solver binary, create a separate configuration such as `run --release --bin solver -- cases/small.toml`. Substitute the actual binary and input path. Record the build profile and thread count when comparing timings.

## Vim for terminal sessions

On a development node with Vim and Make, open the project root and run `:edit src/main.cpp`. For a CMake project already configured with Unix Makefiles in `build/`, try the following from Vim.

```vim
:make -C build
:copen
:cnext
:cprev
```

Vim's [quickfix list](https://vimhelp.org/quickfix.txt.html) jumps between recognised compiler diagnostics. For a failed batch job, open the log with `vim -R slurm-123.out` and search with `/error`. Replace the job number with your own.
