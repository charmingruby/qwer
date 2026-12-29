# Evaluating predictable documentation loading

Every implementation loads the same complete implementation guide, plus both skill bodies. Principles, policy, tests, all five layers, validation, error flow, and transaction safety are no longer individually selected. Examples are grouped in one file. Specialized readings use cumulative evidence-based triggers in `lab-docs`, checked before editing, whenever scope grows, and against the final diff. Unknown triggers require loading rather than omission.

The procedure makes the baseline unconditional and the routing explicit; it does not prove that a model always interprets a task or convention correctly. Validate those interpretations on actual tasks.

## Recorded text volume

Base revision: `ca78e006648ca797d9a5c4ce8dd0899609145ef0`. Counts are Unicode characters, not tokens, billing, or proof of efficacy. The base includes its implementation skill, guide index, principles, policy, testing, and either the complete coding-pattern file or common plus selected layer sections. The proposal includes both skills and the entire implementation guide, including the cross-cutting safety sections moved from Architecture.

| Scope | Previous full-file payload | Previous selected sections | Fixed proposed baseline | Reduction vs selected |
| --- | ---: | ---: | ---: | ---: |
| Usecase | 35,992 | 21,149 | 29,286 | -38.5% |
| Model + usecase | 35,992 | 24,188 | 29,286 | -21.1% |
| Endpoint + usecase | 35,992 | 24,502 | 29,286 | -19.5% |
| All five layers | 35,992 | 33,596 | 29,286 | +12.8% |

The fixed payload is 18.6% smaller than the previous full-file payload. It can be larger than an ideal selected-section baseline for small tasks. That is the explicit cost of always loading essential rules rather than guessing which layer or principle matters. The earlier per-layer savings figures no longer describe this design.

Additional specialized guides, example sections, service instructions/code/manifest, tool wrappers/output, retries, context history, and cached-input pricing are excluded. Count actual required additions for each task. Grouping files does not itself reduce tokens; the savings depend on keeping examples and unrelated specialized material outside the mandatory reading. New features can trigger more reading than localized fixes. No measurement script is included.

## Routing walkthroughs

These expected readings assume the stated scope is confirmed by inspection. All cases load Implementation in full. Additional evidence adds rows; unknowns never remove readings.

| Confirmed scope | Required additions |
| --- | --- |
| Existing usecase-only business fix; no changed contracts, dependencies, transactions, structure, or unclear implementation | None |
| Change a read-modify-write transaction using existing wiring | Examples: Repository and Usecase |
| Change an HTTP request/response contract without changing wiring | Versioning, API documentation, Examples: Endpoint and Usecase |
| Add an event listener and event contract to an HTTP domain | Architecture, Messaging, Versioning, Examples: Module layout and Wiring; all other matching structure sections |
| Add an outbound provider requiring an Erebor capability and new wiring | External integrations, Platform, pinned API, Architecture, Examples: Wiring; other sections where their triggers match |
| Any unresolved trigger after tracing scope | The guide/sections for that trigger; unresolved example responsibility loads Examples in full |

## Validate on matched tasks

1. Use separate fresh conversations and isolated service checkouts at the same revision, with the same model, settings, prompt, and tools. Install matched skill revisions without mixing guide versions.
2. Include a localized bug, model/usecase change, HTTP contract change, transaction change, event/listener feature, and provider integration. Include a task whose scope expands and a service without the reference ticket domain.
3. Record provider-reported input/cached input/output and cost when available, tool calls, guide/example reads, required checks, review corrections, and retries. Include failed attempts and correction turns; do not sum reduction percentages.
4. Confirm the full implementation guide was loaded. Check each trigger against task evidence and final diff, all matched/unknown readings were loaded, and newly discovered scope caused reevaluation. Evaluate behavior, boundaries, transactions, format tags/model reuse, contract/API docs, coverage, and required checks against unchanged conventions.
5. Test same-conversation reuse separately. Reused material must remain available and unchanged; source/context uncertainty requires reopening it. Trigger evaluation still occurs for each task.

The companion Lab PR delegates behavior/navigation to `lab-impl` and conventions to `lab-docs`. Include actual service instructions in combined comparisons. Keep the experiment only if its predictability and total cost justify the baseline overhead without worse correctness, omitted conventions/checks, or greater rework.
