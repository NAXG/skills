# Agent Contract

Use this contract when audit work is delegated. Delegation is optional; the main Agent follows the same evidence rules.

## Contents

- Assignment contract
- Discovery evidence
- Finding evidence
- Coverage output
- Validation handoff
- Truncation handling

## Assignment Contract

Provide each Agent with:

- project paths and explicit exclusions
- assigned languages, modules, trust boundaries, or dimensions
- relevant language, framework, and domain modules
- known entry points and security controls
- previous candidates, rejected findings, and unresolved boundaries

Partition by independent attack surface. Keep a Source-to-Sink path and its security controls within one assignment whenever possible.

Agents must not modify the audited project. They may use any available read-only discovery or analysis capability.

## Required Behavior

1. Start from architecture, entry points, or security-sensitive operations relevant to the assignment.
2. Use the strongest available discovery method; text search is a fallback, not a requirement.
3. Read the enclosing code before classifying a candidate.
4. Trace attacker influence or verify the effective security control.
5. Reject candidates that are unreachable, safely controlled, or irrelevant.
6. Record unavailable source, dynamic dispatch, reflection, callbacks, generated code, and external libraries as explicit boundaries.
7. Report only code actually read.
8. Return structured output before the available response budget is exhausted.

## Discovery Evidence

Report each meaningful discovery activity using:

```text
discovery_evidence:
  - method: framework_inventory | ast | analyzer | text_search | manual
    scope: {files or directories inspected}
    target: {source, sink, control, configuration, or dependency family}
    discovered: {candidate count}
    reviewed: {candidate count}
    limitations: {unresolved boundaries or none}
```

Rules:

- A match is not a finding.
- A zero-result search does not prove absence.
- Different discovery methods may contribute to the same candidate set.
- Record the effective scope, not only the query or tool name.

## Finding Output

```text
===AGENT_RESULT===
agent_id: {id}
assignment: {scope}
modules_loaded: {files}
coverage: D1={status},...,D10={status}
limitations: {list or none}

discovery_evidence:
  - method: {method}
    scope: {scope}
    target: {target}
    discovered: {n}
    reviewed: {n}
    limitations: {text}

[F-001] {severity} | {CWE or category} | {title}
  file: {path}:{line}
  confidence: verified | high | medium | unresolved
  source: {attacker-controlled origin or control entry}
  propagation: {relevant transformations and security controls}
  sink: {security-sensitive operation or impact point}
  evidence: {actual code, at most 3 lines}
  preconditions: {authentication, role, configuration, or environment}
  impact: {bounded impact statement}
  validation: pass | partial | unresolved

===AGENT_RESULT_END===
```

Finding rules:

- Use IDs local to the Agent; the main thread renumbers after deduplication.
- Direct Source-to-Sink paths are valid; do not add artificial call depth.
- A broken path is not Critical or High unless independent evidence resolves the boundary.
- Similar occurrences with the same root cause may be grouped, but preserve every affected location.

## Coverage Output

Use the definitions in `coverage-matrix.md`:

- `✅`: applicable attack surface enumerated and material candidates reviewed
- `⚠️`: partial review, sampling, or unresolved boundary
- `❌`: not audited
- `N/A`: architecture evidence shows the dimension does not apply

Coverage must reference discovery evidence. Search volume, tool count, and zero-result queries are not coverage evidence.

## Validation Handoff

For every Critical or High candidate, include the decisive files and unresolved questions needed by a validator.

A validation Agent must independently read the decisive code. It may confirm, downgrade, reject, or leave the finding unresolved. It must not trust excerpts without checking their source.

## Format and Truncation

Missing `===AGENT_RESULT_END===` indicates truncation.

- Preserve only complete findings and complete discovery records.
- Mark affected dimensions `⚠️`.
- Continue with a narrower assignment or in the main thread.
- Do not elevate findings recovered from incomplete output.

Read `agent-output-recovery.md` for the recovery procedure.
