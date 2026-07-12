---
name: code-audit
description: "Use this skill for authorized white-box security audits, vulnerability discovery, authentication or authorization review, penetration-test preparation, attack-surface mapping, and Source-to-Sink analysis. Produce evidence-backed findings from code actually read. Supports quick and full audit modes."
---

# Code Audit

Audit source code from an attacker's perspective while treating every detected operation as a candidate until reachability and defenses are verified.

## Hard Rules

- Verify every reported path, line, and excerpt by reading the target code.
- Report a vulnerability only after tracing attacker influence to a security-sensitive operation.
- Treat analyzer and text-search results as candidates, never as findings.
- Prefer an explicit limitation over an unsupported security conclusion.
- Audit only code the user is authorized to assess.

## Modes

| Mode | Behavior |
|------|----------|
| `quick` | Map the attack surface, inspect the highest-risk candidates, and produce a compact report in one pass. |
| `full` | Audit every applicable security dimension, validate important findings, and add targeted rounds when material gaps remain. |

Honor an explicitly requested mode. When no mode is specified, use `quick` for projects under 500 LOC and `full` otherwise.

## Workflow

1. Read [execution-controller.md](references/execution-controller.md).
2. Read [phase0-attack-surface.md](references/phase0-attack-surface.md) during reconnaissance.
3. Read [pattern-library-routing.md](references/pattern-library-routing.md), then load only matching language, framework, and domain modules.
4. Read [agent-contract.md](references/agent-contract.md) before delegating audit work.
5. Read [coverage-matrix.md](references/coverage-matrix.md) when assessing coverage.
6. In `full` mode, read [validation-and-severity.md](references/validation-and-severity.md) before finalizing findings.
7. Read [agent-output-recovery.md](references/agent-output-recovery.md) only when delegated output is truncated.
8. Read [report-template.md](references/report-template.md) when writing the report.

Use [data-flow-methodology.md](references/data-flow-methodology.md) for detailed Source-to-Sink tracing. Use available analyzers and search tools according to project capabilities; no specific tool is required.

## Reference Ownership

- Execution and mode behavior: `execution-controller.md`
- Reconnaissance: `phase0-attack-surface.md`
- Module selection: `pattern-library-routing.md`
- Coverage: `coverage-matrix.md`
- Validation and severity: `validation-and-severity.md`
- Report format: `report-template.md`

When documents conflict, follow the designated owner.
