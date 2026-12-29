# Evaluating documentation context

This change separates required layer rules from examples, preserves the previous coding-pattern anchors, and adds concern-based reading selection. It also permits reuse of available, unchanged guidance within a conversation. Principles, project policy, required tests, and project checks still apply.

## Reproduce the payload comparison

From qwer, run with the revision immediately before this change:

```sh
python3 scripts/measure-lab-context.py --base ca78e006648ca797d9a5c4ce8dd0899609145ef0
```

The script uses Python's standard library and counts Unicode characters. If `tiktoken` is installed in your Python environment, supply the encoding appropriate to your evaluation:

```sh
python3 scripts/measure-lab-context.py --base ca78e006648ca797d9a5c4ce8dd0899609145ef0 --encoding o200k_base
```

An encoding count is not necessarily the model/provider's billed usage. Tool wrappers and conversation messages add tokens; cached input can have different pricing.

The previous skill already allowed reading selected layer sections. Compare against that baseline as well as loading the entire file:

| Scenario | Previous full file | Previous selected sections | Proposed rules | Proposed + layer examples | Reduction vs selected |
| --- | ---: | ---: | ---: | ---: | ---: |
| Usecase | 35,992 | 21,149 | 17,852 | 20,323 | 15.6% |
| Model + usecase | 35,992 | 24,188 | 19,468 | 23,556 | 19.5% |
| Endpoint + usecase | 35,992 | 24,502 | 19,859 | 23,878 | 18.9% |
| All five layers | 35,992 | 33,596 | 24,843 | 33,588 | 26.1% |

Numbers are characters, not billed tokens. They include the implementation skill, index, project policy, principles, testing, common rules, and selected patterns. The example column loads every example for the selected layers, rather than assuming examples are always free to omit. Concern-specific guides, service instructions/code, manifest, layout/test examples, tool calls/output, retries, and pricing are excluded. Add all actual task readings before evaluating savings. Smaller files can require more tool calls; batch independent reads.

No code example or bullet rule from the previous coding-pattern guide was removed. Examples retain their explanatory context. Model checks formerly repeated in the skill now link to the complete model rules. Other guides have not been rewritten or stripped of their requirements.

## Validate on real tasks

1. Compare base and proposed workflows in separate fresh conversations and isolated checkouts from the same service revision. Use the same model, settings, instructions, available tools, and task prompt. Prepare matched base/proposed skill installations without mixing revisions.
2. Include a localized bug, a model/usecase change, an HTTP/usecase change, and a feature involving wiring or transactions. Repeat enough matched tasks to avoid drawing conclusions from a single run.
3. Record provider-reported input, cached input, output, total usage/cost when available; also record tool calls, guide/example reads, check results, review corrections, and retries. Include failed attempts and correction turns in total cost. Do not sum reduction percentages.
4. Review behavior, architectural boundaries, transactions, format tags/model reuse, API contracts/docs, test coverage, and required checks against the unchanged conventions. Confirm the agent expanded its reading when scope grew or an example became necessary.
5. Separately compare follow-up tasks in the same conversation to evaluate reuse. Do not use warm-context results as the baseline for fresh conversations. Reopen guidance after context loss, source changes, or uncertainty.

The accompanying Lab change adds navigation and command hints to `AGENTS.md`. It increases initial instruction size and pays off only if it avoids enough repeated discovery. Include that overhead in a combined evaluation. Test QWER alone and the combined pair to distinguish their effects.

Keep the change only if total task cost improves without worse correctness, missed conventions/checks, or greater review/rework. If a task fails because reading selection missed a concern, fix the routing or require the relevant example; do not weaken its quality checks.
