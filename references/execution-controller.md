# Execution Controller

Use this file as the authority for audit modes, phases, state, and completion conditions.

## Contents

- Mode selection
- Capability detection
- Audit phases
- Quick mode
- Full mode
- State and recovery
- Completion conditions

## Mode Selection

Supported modes are `quick` and `full`.

- Honor an explicit user selection.
- Default projects under 500 LOC to `quick`; otherwise default to `full`.
- Project size changes the amount of work, not the selected mode.

## Capability Detection

Before planning the audit, identify available capabilities:

- file enumeration and code reading
- text search
- language-aware or AST analysis
- project-provided linters or security analyzers
- Semgrep or equivalent static analysis
- delegated or parallel Agents
- dependency advisory tools

Missing optional capabilities do not block the audit. Use the strongest available method, record limitations, and fall back to direct code inspection.

Run Semgrep only when it is installed and one of these is true:

- the project contains a Semgrep configuration;
- a bundled or explicitly selected rule set is available;
- the environment permits retrieving a named rule set.

Do not run an unpinned online ruleset by default. Semgrep results are candidate evidence and do not affect coverage until reviewed.

## Audit Phases

### 1. Reconnaissance

Read `phase0-attack-surface.md` and produce:

- project languages, frameworks, modules, and scale
- dependency and configuration inventory
- external entry points and trust boundaries
- authentication and authorization control locations
- security-sensitive components and unavailable source boundaries

Reconnaissance is complete when the relevant attack surface is concrete enough to route the audit. Empty categories are acceptable when supported by architecture evidence.

### 2. Candidate Discovery

Build candidate sets for each applicable security dimension.

Prefer, in order:

1. framework and build metadata
2. language-aware or AST tools
3. project-provided analyzers
4. Semgrep or equivalent analyzers
5. text search
6. manual code navigation

For every discovery activity, record:

```text
discovery_evidence:
  method: framework_inventory | ast | analyzer | text_search | manual
  scope: {files or directories inspected}
  target: {source, sink, control, or configuration family}
  candidates: {discovered count}/{reviewed count}
  limitations: {unresolved boundaries or none}
```

A candidate is not a vulnerability. Read its context and determine whether it is relevant before tracing it.

### 3. Data-Flow and Control Review

For sink-driven dimensions, trace attacker influence through transformations and controls to the sensitive operation.

For control-driven dimensions, enumerate sensitive operations and verify authentication, authorization, ownership, and state-transition enforcement.

For configuration-driven dimensions, identify active configuration paths and verify the effective setting rather than isolated literals.

Stop tracing when the path is disproven, confirmed, or reaches an unavailable boundary. Record unavailable boundaries as limitations instead of guessing.

### 4. Validation

In `full` mode, validate every Critical or High candidate and any disputed Medium candidate using `validation-and-severity.md`.

Use delegated validation when supported. Otherwise re-read the decisive code path in the main thread. Independent validation is a quality technique, not a platform requirement.

### 5. Reporting

Generate the user-facing report from `report-template.md`.

Do not expose internal phase markers, Agent registries, tool counters, or orchestration state in the default report. Include methodology details only when they materially explain confidence or limitations.

## Quick Mode

Quick mode performs one pass:

1. Map entry points, trust boundaries, and security controls.
2. Prioritize authentication, authorization, injection, file, deserialization, and outbound-request candidates that apply to the project.
3. Review the highest-impact reachable candidates within the available budget.
4. Produce a compact report with reviewed and unreviewed areas.

Quick mode never claims complete coverage unless all applicable candidate sets were actually reviewed.

## Full Mode

Full mode performs the complete phase sequence and covers every applicable D1-D10 dimension.

After the first pass, add a targeted round only when at least one material gap remains:

- an applicable dimension is unreviewed;
- authentication or authorization coverage is incomplete;
- a Critical or High candidate has an unresolved data-flow boundary;
- a high-risk module or trust boundary was not inspected;
- analyzer results remain unclassified.

Each additional round must target named gaps and avoid repeating completed discovery. Stop when material gaps are resolved or after three rounds. Remaining gaps become report limitations.

## Delegation

When parallel Agents are available, partition work by independent attack surface, language boundary, or security track. Do not split tightly coupled call chains across Agents.

When delegation is unavailable or inefficient, perform the same work in the main thread. The output and evidence requirements remain unchanged.

Delegated work must follow `agent-contract.md`. Truncated output follows `agent-output-recovery.md`.

## State and Recovery

Track these internal states without requiring user-visible markers:

```text
reconnaissance -> discovery -> review -> validation -> report
```

Recovery rules:

- Incomplete reconnaissance: broaden architecture inspection once, then continue with explicit limitations.
- Analyzer failure: record the failure and use another discovery method.
- Delegated Agent failure: retry only with a narrower independent scope; otherwise continue in the main thread.
- Broken data-flow boundary: record the exact boundary and cap confidence accordingly.
- Conflicting findings: re-read the shared evidence and resolve before reporting.
- Budget exhaustion: preserve verified findings and list unreviewed candidate sets.

## Completion Conditions

An audit may be reported when:

- every finding references code actually read;
- every finding distinguishes source, propagation or control, and sink or impact point;
- analyzer candidates are classified as confirmed, rejected, or unresolved;
- `full` mode reviewed every applicable dimension or documented the remaining limitation;
- Critical and High findings have been validated or marked unresolved;
- duplicate findings have been merged by root cause;
- the report follows `report-template.md`.

Coverage percentages, zero-result searches, phase markers, and Agent counts are not completion evidence by themselves.
