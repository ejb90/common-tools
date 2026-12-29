# Editors and IDEs

This page compares editors for local and cluster-based scientific development and links to setup guides.

| Editor | Use case | Guide |
| --- | --- | --- |
| [VS Code](https://code.visualstudio.com/) | Python, Rust and compiled solvers; remote development on a host. Keep large output trees outside the workspace. | [Remote SSH](https://code.visualstudio.com/docs/remote/ssh) · [Python environments](https://code.visualstudio.com/docs/python/environments) · [rust-analyzer setup](https://rust-analyzer.github.io/book/installation.html) |
| [PyCharm](https://www.jetbrains.com/pycharm/) | Debug Python readers and run pytest. Select the project's `.venv/bin/python` after syncing with uv. | [Python interpreters](https://www.jetbrains.com/help/pycharm/configuring-python-interpreter.html) · [pytest](https://www.jetbrains.com/help/pycharm/pytest.html) |
| [Vim](https://www.vim.org/) | Edit over SSH or inspect logs. The quickfix list jumps to compiler diagnostics. | [Quickfix guide](https://vimhelp.org/quickfix.txt.html) |
