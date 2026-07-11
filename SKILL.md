---
name: code-audit
description: "Audit source code for security vulnerabilities using white-box Source-to-Sink analysis. Use when asked to find vulnerabilities, review authentication or authorization, prepare for penetration testing, trace attacker-controlled data flows, assess OWASP coverage, or produce a security audit report. Supports quick, standard, and deep modes."
---

# Code Audit

Perform white-box security audits from an attacker's perspective. Treat untrusted-input paths as candidates until reachability and defenses are verified.

## Hard Rules

- Verify every reported file and code excerpt with available file-reading tools.
- Report findings only from files actually read.
- Trace each finding as Source → Propagation → Sink.
- Enumerate relevant vulnerability dimensions before prioritizing them by attack surface, impact, and exploitation complexity.
- Prioritize authentication and authorization paths because bypasses amplify downstream impact.
- Prefer missing a finding over reporting an unverified vulnerability.

## Choose a Mode

| Mode | Use | Rounds | Coverage Target | Report |
|------|-----|--------|-----------------|--------|
| `quick` | Fast scan or CI feedback | 1 | ≥80% of applicable dimensions | Compact |
| `standard` | Regular security audit | 1-2 | ≥80% and D1-D3 covered | Full |
| `deep` | Critical systems and attack chains | 2-3 | ≥90% and D1-D3 covered | Full |

Honor an explicitly requested mode. When no mode is specified, use `quick` for projects under 500 LOC and `standard` otherwise.

## Execute the Audit

1. Read [execution-controller.md](references/execution-controller.md) and follow its phase sequence and report gates.
2. Read [phase0-attack-surface.md](references/phase0-attack-surface.md) during reconnaissance.
3. Read [pattern-library-routing.md](references/pattern-library-routing.md), then load only the matching language, framework, and security-domain modules.
4. Read [agent-contract.md](references/agent-contract.md) before launching audit Agents.
5. For `standard` and `deep`, read [coverage-matrix.md](references/coverage-matrix.md) after Phase 2 and [validation-and-severity.md](references/validation-and-severity.md) during Phase 4.
6. Read [agent-output-recovery.md](references/agent-output-recovery.md) only when an Agent result is truncated.
7. Read [report-template.md](references/report-template.md) when producing the final report.

Use [data-flow-methodology.md](references/data-flow-methodology.md) when a language or domain module requires detailed taint-flow guidance. Semgrep is optional; its execution and fallback rules are defined only in the execution controller.

## Reference Ownership

- Execution order and gates: `execution-controller.md`
- Reconnaissance and project-type adaptation: `phase0-attack-surface.md`
- Coverage definitions and thresholds: `coverage-matrix.md`
- Validation and severity: `validation-and-severity.md`
- Agent output format: `agent-contract.md`
- Report structure: `report-template.md`
- Module selection: `pattern-library-routing.md`

If documents conflict, use the owner listed above rather than combining competing rules.
