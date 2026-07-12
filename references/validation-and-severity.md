# Validation and Severity

Validate candidates before reporting them. Keep exploitability confidence separate from impact severity.

## Contents

- Candidate classification
- Validation procedure
- Confidence
- Severity
- Safe reproduction evidence
- Deduplication and attack chains

## Candidate Classification

Every reviewed candidate ends as one of:

- `confirmed`: evidence establishes attacker influence, ineffective controls, and security impact;
- `rejected`: evidence establishes irrelevance, unreachability, or an effective control;
- `unresolved`: an unavailable boundary, configuration, runtime fact, or missing source prevents a conclusion.

Analyzer output follows the same classification. Unreviewed analyzer hits are unresolved, not findings.

## Validation Procedure

Validate Critical and High candidates in full mode. Validate disputed Medium candidates when the conclusion depends on an uncertain boundary.

### 1. Flow or Control Completeness

- Confirm the source or security decision entry.
- Confirm the influential propagation, policy, or state transition.
- Confirm the sink or impact point.
- Re-read decisive callers, middleware, configuration, and wrappers.

### 2. Defense Effectiveness

- Identify every relevant defense.
- Evaluate it for the exact sink context and active configuration.
- Distinguish allowlisting, parameterization, encoding, normalization, and authorization from naming or comments that merely imply safety.

### 3. Preconditions

Determine authentication, role, tenant, network, timing, configuration, user interaction, and deployment requirements. Do not assume a default environment when exploitation needs a special setting.

### 4. Impact

State the maximum impact supported by the verified path. Separate direct impact from hypothetical chained impact.

Any unresolved decisive step keeps the candidate unresolved or lowers confidence. Do not compensate for missing evidence by increasing severity.

## Independent Validation

Use another Agent when available and proportionate. Otherwise perform a fresh main-thread read of the decisive path.

Independent validation must use source code and active configuration, not only the original finding excerpt. It may confirm, reject, downgrade, or leave the candidate unresolved.

## Confidence

| Confidence | Evidence |
|------------|----------|
| `verified` | Complete path or control failure, effective configuration known, and safe reproduction evidence available. |
| `high` | Complete path and ineffective defense established; reproduction depends on an environment detail. |
| `medium` | Material path is plausible but one non-decisive boundary or condition remains uncertain. |
| `unresolved` | A decisive source, control, sink, or runtime boundary is unknown. |

Critical and High findings require `verified` or `high` confidence. Otherwise report them as unresolved candidates or lower the severity supported by evidence.

## Severity

Assign severity qualitatively from reachability, impact, prerequisites, and defense strength.

| Severity | Guidance |
|----------|----------|
| `Critical` | Practical path to broad system compromise, arbitrary code execution, cross-tenant compromise, or similarly catastrophic impact with low barriers. |
| `High` | Substantial confidentiality, integrity, availability, privilege, or tenant impact with realistic prerequisites. |
| `Medium` | Demonstrable security impact limited by scope, privileges, interaction, or significant preconditions. |
| `Low` | Narrow hardening issue or low-impact weakness with difficult exploitation. |
| `Info` | Security-relevant observation without a demonstrated vulnerability. |

Do not derive severity from finding type alone. Authentication requirements do not automatically cap impact, and an unauthenticated route does not automatically make a finding Critical.

### Optional CVSS

CVSS is optional. Include it only when the report contains:

- the complete standard vector;
- the CVSS version;
- a score produced from that vector using a compatible calculator.

Do not translate the qualitative rubric or an internal score into a CVSS number.

## Safe Reproduction Evidence

Critical and High findings require either:

- a non-destructive reproduction procedure;
- a test or request demonstrating the failed control;
- a precise feasibility argument grounded in the complete code path.

Do not require weaponized payloads, destructive execution, live exploitation, or access outside the authorized source and environment. State why reproduction was not performed when it would be unsafe or unavailable.

## Deduplication

Merge findings when they share the same root cause and security control failure. Preserve all affected locations and choose severity from the highest verified impact.

Keep findings separate when they require independent fixes, permissions, or exploit paths even if they share a CWE.

Renumber final findings sequentially as `F-001`, `F-002`, and so on.

## Attack Chains

Create a chain only when:

1. every component finding is independently confirmed;
2. the output or capability from one step satisfies the verified precondition of the next;
3. the combined impact is supported by code and configuration evidence.

Report individual severity separately from chain impact. Do not raise an individual finding solely because it could participate in a hypothetical chain.
