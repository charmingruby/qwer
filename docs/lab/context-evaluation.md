# Evaluating documentation context

This change separates required layer rules from examples, preserves the previous coding-pattern anchors, and adds concern-based reading selection. It also permits reuse of available, unchanged guidance within a conversation. Principles, project policy, required tests, and project checks still apply.

## Recorded payload comparison

The table records the Unicode character counts measured while preparing this change, against base revision `ca78e006648ca797d9a5c4ce8dd0899609145ef0`. No measurement script is included. Provider-reported usage from matched tasks is needed to assess actual token consumption and cost.

The previous skill already allowed reading selected layer sections. Compare against that baseline as well as loading the entire file:

| Scenario | Previous full file | Previous selected sections | Proposed rules | Proposed + layer examples | Reduction vs selected |
| --- | ---: | ---: | ---: | ---: | ---: |
| Usecase | 35,992 | 21,149 | 18,034 | 20,505 | 14.7% |
| Model + usecase | 35,992 | 24,188 | 19,650 | 23,738 | 18.8% |
| Endpoint + usecase | 35,992 | 24,502 | 20,041 | 24,060 | 18.2% |
| All five layers | 35,992 | 33,596 | 25,025 | 33,770 | 25.5% |

Numbers are characters, not billed tokens. They include the implementation skill, index, project policy, principles, testing, common rules, and selected patterns. The example column loads every example for the selected layers, rather than assuming examples are always free to omit. Concern-specific guides, service instructions/code, manifest, layout/test examples, tool calls/output, retries, and pricing are excluded. Add all actual task readings before evaluating savings. Smaller files can require more tool calls; batch independent reads.

No code example or bullet rule from the previous coding-pattern guide was removed. Examples retain their explanatory context. Model checks formerly repeated in the skill now link to the complete model rules. Other guides have not been rewritten or stripped of their requirements.

## Validate on real tasks

1. Compare base and proposed workflows in separate fresh conversations and isolated checkouts from the same service revision. Use the same model, settings, instructions, available tools, and task prompt. Prepare matched base/proposed skill installations without mixing revisions.
2. Include a localized bug, a model/usecase change, an HTTP/usecase change, and a feature involving wiring or transactions. Repeat enough matched tasks to avoid drawing conclusions from a single run.
3. Record provider-reported input, cached input, output, total usage/cost when available; also record tool calls, guide/example reads, check results, review corrections, and retries. Include failed attempts and correction turns in total cost. Do not sum reduction percentages.
4. Review behavior, architectural boundaries, transactions, format tags/model reuse, API contracts/docs, test coverage, and required checks against the unchanged conventions. Confirm the agent expanded its reading when scope grew or an example became necessary.
5. Separately compare follow-up tasks in the same conversation to evaluate reuse. Do not use warm-context results as the baseline for fresh conversations. Reopen guidance after context loss, source changes, or uncertainty.

The accompanying Lab change delegates navigation and verification discovery to `lab-impl`, removing assumptions about a local ticket domain. The skill discovers current domains, tests, and commands. Include the actual service instruction size in combined evaluations, and test QWER alone and the pair separately.

Keep the change only if total task cost improves without worse correctness, missed conventions/checks, or greater review/rework. If a task fails because reading selection missed a concern, fix the routing or require the relevant example; do not weaken its quality checks.
