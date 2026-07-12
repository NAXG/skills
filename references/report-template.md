# Security Audit Report

Produce a concise user-facing report. Internal orchestration state, Agent registries, phase markers, and tool counters are excluded by default.

## Contents

- Executive summary
- Finding statistics
- Coverage
- Findings
- Limitations
- Recommendations
- Optional attack chains

## Report Template

```markdown
# Security Audit Report

## Executive Summary

- Mode: quick | full
- Scope: [audited paths and components]
- Result: [short conclusion]
- Confirmed findings: [count by severity]
- Overall confidence: high | medium | limited

## Finding Statistics

| Severity | Count |
|----------|-------|
| Critical | 0 |
| High | 0 |
| Medium | 0 |
| Low | 0 |
| Info | 0 |

## Coverage

| Dimension | Status | Candidates reviewed | Evidence or limitation |
|-----------|--------|---------------------|------------------------|
| D1 Injection | ✅/⚠️/❌/N/A | 0/0 | |
| D2 Authentication | ✅/⚠️/❌/N/A | 0/0 | |
| D3 Authorization | ✅/⚠️/❌/N/A | 0/0 | |
| D4 Deserialization and Parsing | ✅/⚠️/❌/N/A | 0/0 | |
| D5 File Operations | ✅/⚠️/❌/N/A | 0/0 | |
| D6 Server-Side Requests | ✅/⚠️/❌/N/A | 0/0 | |
| D7 Cryptography and Secrets | ✅/⚠️/❌/N/A | 0/0 | |
| D8 Security Configuration | ✅/⚠️/❌/N/A | 0/0 | |
| D9 Business Logic and Concurrency | ✅/⚠️/❌/N/A | 0/0 | |
| D10 Supply Chain and Build | ✅/⚠️/❌/N/A | 0/0 | |

## Findings

### [F-001] [Severity] Title

- CWE/Category: [identifier]
- Confidence: verified | high | medium
- Location: `path:line`
- Preconditions: [authentication, role, configuration, environment]
- Source: [attacker-controlled origin or control entry]
- Propagation/Control: [relevant path and failed defense]
- Sink/Impact Point: [security-sensitive operation]
- Impact: [bounded impact]
- Evidence:

```text
[at most three decisive lines read from the source]
```

- Safe reproduction or feasibility evidence: [non-destructive evidence]
- Recommendation: [root-cause fix]
- Optional CVSS: [version, vector, and score only when complete]

## Audit Limitations

- [unreviewed paths, unavailable source, runtime assumptions, analyzer failures, or unresolved candidates]

## Recommendations

1. [highest-priority root-cause action]
2. [next action]
```

## Finding Admission

Include a finding only when:

- its file and line were read;
- the source or security decision entry is identified;
- propagation or the failed control is explained;
- the sink or impact point is identified;
- preconditions and impact are bounded;
- evidence supports the selected severity and confidence.

Pattern matches, isolated insecure-looking calls, stale version tables, and unresolved analyzer hits are not reportable vulnerabilities.

## No-Finding Reports

When no confirmed vulnerabilities are found:

- state that no confirmed findings were identified in the reviewed scope;
- retain the coverage matrix and limitations;
- do not claim the project is secure;
- include unresolved candidates only in limitations, not finding statistics.

## Limitations

Always disclose material constraints, including:

- excluded, generated, vendor, or unavailable code;
- incomplete entry-point or control enumeration;
- runtime configuration that could not be resolved;
- dependency advisories that were not checked;
- analyzer failures or output not reviewed;
- dynamic or cross-service boundaries that prevented tracing;
- quick-mode dimensions not reviewed.

## Recommendations

Recommendations must address root causes and preserve existing application behavior. Prioritize confirmed high-impact issues before general hardening.

Do not propose a broad rewrite when a narrow control, query, permission, parser, or configuration change resolves the finding.

## Optional Attack Chains

Add this section only for verified chains:

```markdown
## Verified Attack Chains

### Chain 1: [title]

1. [confirmed finding and gained capability]
2. [verified transition]
3. [confirmed downstream finding]

- Preconditions: [combined prerequisites]
- Combined impact: [evidence-backed impact]
- Unverified assumptions: [none or list]
```

## Final Check

- Finding IDs are sequential `F-001` values and do not encode severity.
- Statistics match the admitted findings.
- Duplicate root causes are merged.
- CVSS entries include a complete standard vector or are omitted.
- Unresolved candidates are limitations, not confirmed findings.
- The default report contains no internal phase or Agent bookkeeping.
