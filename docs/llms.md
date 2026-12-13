# LLMs and coding agents

Use a language model to trace a calculation across source files, explain a compiler error or draft a plotting script. Start with a question whose answer you can check independently.

## Choose a Linux setup

| Tool | When to use it | Getting started |
| --- | --- | --- |
| [Ollama](https://docs.ollama.com/linux) | Run a model on your workstation for a short question about an equation or log extract. | Try `ollama run qwen3:8b` if the [model](https://ollama.com/library/qwen3:8b) fits your machine. The first run downloads the weights. |
| [OpenCode](https://opencode.ai/docs/providers/) | Follow an input parameter from a case file through the reader to the solver. | From the checkout, use [`ollama launch opencode`](https://docs.ollama.com/integrations/opencode) and select a local coding model. |
| [Codex CLI](https://developers.openai.com/codex/cli/reference/) | Review a proposed change, inspect a diff or work through a small reproducer in the terminal. | Use [`ollama launch codex`](https://docs.ollama.com/integrations/codex) or run `codex --oss --local-provider ollama` with a suitable installed model. |

The local route uses your own CPU or GPU and needs no paid inference service. Choose a downloaded model with tool support for agent tasks. Hosted models can incur charges. Check the selected provider and any external tools before sharing unpublished inputs. On a cluster, use an approved compute allocation for inference.

## Worked example · investigate a lost order of accuracy

Suppose a diffusion solver converges at first order after a boundary condition change. Give the agent the two revisions, mesh sizes, timestep, error norm and a small case. A useful first prompt is specific about what evidence to return.

> Compare the boundary stencil before and after this change. Trace how each ghost value enters the first interior cell. Cite the files and functions. Derive the leading error term for a smooth field and suggest one experiment that separates boundary error from timestep error. Leave the code unchanged.

1. **Inspect the evidence.** Open the cited functions. Check the normal direction, cell-centre distance and whether the stored values are point samples or cell averages.
2. **Check the maths.** Derive the stencil independently. Compare the agent's prediction with a [mesh refinement study](verification.md) using a smaller timestep.
3. **Review the change.** Ask for a minimal diff and a small regression case. Check whether the proposed fix also changes tolerances, reference outputs or input data.

Put recurring project conventions in [AGENTS.md](agents.md). When an answer mentions a paper, [find the original](papers.md) and check the relevant equation before citing it in a [report](reports.md).
