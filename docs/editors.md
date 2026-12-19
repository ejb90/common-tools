# Editors and IDEs

Choose an editor based on where the code runs and how you like to work. For a
local Python reader, a debugger and a small sample file are often enough. For
cluster work, check the site's policy on remote editors and development hosts.

| Editor | When to use it | Guide |
| --- | --- | --- |
| [VS Code](https://code.visualstudio.com/) | Work across Python, Rust and compiled solvers, or edit a checkout on a development host. Select the project interpreter and keep large output trees outside the workspace. | [Remote SSH](https://code.visualstudio.com/docs/remote/ssh) · [Python environments](https://code.visualstudio.com/docs/python/environments) · [rust-analyzer setup](https://rust-analyzer.github.io/book/installation.html) |
| [PyCharm](https://www.jetbrains.com/pycharm/) | Debug Python readers and run pytest locally. The free core features cover this setup. Select the project's `.venv/bin/python` after syncing with uv. | [Python interpreters](https://www.jetbrains.com/help/pycharm/configuring-python-interpreter.html) · [pytest](https://www.jetbrains.com/help/pycharm/pytest.html) |
| [Vim](https://www.vim.org/) | Edit files in a terminal over SSH or inspect a batch log. Use the quickfix list to jump between compiler diagnostics. | [Quickfix guide](https://vimhelp.org/quickfix.txt.html) |

For a CMake project configured in `build/`, Vim can run the build and open
its diagnostics with `:make -C build` and `:copen`. Use `:cnext` and
`:cprev` to move between entries.

A remote editor session does not allocate compute nodes. Submit simulation jobs
through the site scheduler and follow the site's guidance for running work on
shared hosts.
