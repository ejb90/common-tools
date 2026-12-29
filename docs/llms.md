# LLMs and coding agents

Language models can explain code and errors, while coding agents can inspect and modify repositories. Verify their output against the code, tests and scientific assumptions. This page compares local runtimes and coding agents.

## Choose a Linux setup

| Tool | Type | Use case | More links |
| --- | --- | --- | --- |
| [Ollama](https://docs.ollama.com/linux) | <span class="role-badge role-runtime">Model runtime</span> | Run a model on a workstation or provide a local model endpoint; start with `ollama run qwen3:8b` if it fits the machine. The first run downloads the weights. | [Qwen3 model](https://ollama.com/library/qwen3:8b) · [Linux setup](https://docs.ollama.com/linux) |
| [vLLM](https://docs.vllm.ai/en/stable/getting_started/quickstart/) | <span class="role-badge role-runtime">Model runtime</span> | Serve models through an API for concurrent users or applications, especially on GPU servers. | [Quickstart](https://docs.vllm.ai/en/stable/getting_started/quickstart/) · [Supported models](https://docs.vllm.ai/en/stable/models/supported_models.html) |
| [OpenCode](https://opencode.ai/) | <span class="role-badge role-agent">Coding agent</span> | Inspect a repository, trace code and propose or make changes using configured tools. | [Documentation](https://opencode.ai/docs/) · [Providers](https://opencode.ai/docs/providers/) |
| [Codex CLI](https://developers.openai.com/codex/cli/) | <span class="role-badge role-agent">Coding agent</span> | Review changes, inspect diffs and investigate small reproducers in the terminal. | [Setup guide](https://developers.openai.com/codex/cli/) · [Ollama integration](https://docs.ollama.com/integrations/codex) |
| [Cline](https://github.com/cline/cline) | <span class="role-badge role-agent">Coding agent</span> | Work interactively in an IDE or terminal while the agent edits files and runs commands under your approval. | [Documentation](https://docs.cline.bot/) · [CLI](https://docs.cline.bot/cline-cli/overview) |
| [Aider](https://aider.chat/) | <span class="role-badge role-agent">Coding agent</span> | Make a focused change in a Git repository and review the resulting diff in the terminal. | [Install](https://aider.chat/docs/install.html) · [Usage](https://aider.chat/docs/usage.html) |

Compare model capability, speed and price with [Artificial Analysis](https://artificialanalysis.ai/models/), then evaluate shortlisted models on representative tasks. Local inference uses workstation or cluster hardware; hosted models may incur charges. Check model tool support for agent tasks and review provider and external-tool data handling before sharing unpublished inputs. Use an approved compute allocation for cluster inference.

Put recurring project conventions in [AGENTS.md](agents.md). When an answer mentions a paper, [find the original](papers.md) and check the relevant equation before citing it in a [report](reports.md).
