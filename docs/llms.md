# LLMs and coding agents

Language models can explain code and errors, while coding agents can inspect and modify repositories. Verify their output against the code, tests and scientific assumptions. This page compares local runtimes and coding agents.

## Choose a Linux setup

| Tool | Use case | Getting started |
| --- | --- | --- |
| [Ollama](https://docs.ollama.com/linux) | Run a model on a workstation or provide a local model endpoint to another tool. | Run `ollama run qwen3:8b` if the [model](https://ollama.com/library/qwen3:8b) fits the machine. The first run downloads the weights. |
| [vLLM](https://docs.vllm.ai/en/stable/getting_started/quickstart/) | Serve models through an API for concurrent users or applications, especially on GPU servers. | Follow the quickstart to install vLLM and run `vllm serve` with a supported model. |
| [OpenCode](https://opencode.ai/) | Inspect a repository, trace code and propose or make changes using configured tools. | Connect it to a hosted or local model provider from the checkout. |
| [Codex CLI](https://developers.openai.com/codex/cli/) | Review changes, inspect diffs and investigate small reproducers in the terminal. | Follow the [Codex CLI setup guide](https://developers.openai.com/codex/cli/). For a local model, use [`ollama launch codex`](https://docs.ollama.com/integrations/codex). |
| [Cline](https://github.com/cline/cline) | Work interactively in an IDE or terminal while the agent edits files and runs commands under your approval. | Install the editor extension or CLI and configure a model provider. |
| [Aider](https://aider.chat/) | Make a focused change in a Git repository and review the resulting diff in the terminal. | Install Aider and configure a supported model provider before starting it in the checkout. |

Compare model capability, speed and price with [Artificial Analysis](https://artificialanalysis.ai/models/), then evaluate shortlisted models on representative tasks. Local inference uses workstation or cluster hardware; hosted models may incur charges. Check model tool support for agent tasks and review provider and external-tool data handling before sharing unpublished inputs. Use an approved compute allocation for cluster inference.

Put recurring project conventions in [AGENTS.md](agents.md). When an answer mentions a paper, [find the original](papers.md) and check the relevant equation before citing it in a [report](reports.md).
