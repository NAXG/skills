# Security Coverage Matrix

Use D1-D10 as an internal coverage model. It overlaps with OWASP categories but is not a claim of formal OWASP Top 10 certification.

## Contents

- Status definitions
- N/A rules
- Coverage tracks
- D1-D10 questions
- Mode requirements

## Status Definitions

| Status | Meaning |
|--------|---------|
| `✅` | Applicable attack surface was enumerated and material candidates were reviewed with code evidence. |
| `⚠️` | Review was partial, sampled, or blocked by an unresolved boundary. |
| `❌` | The dimension was not audited. |
| `N/A` | Architecture, dependencies, and exposed functionality show that the dimension does not apply. |

Every status must cite discovery evidence or a concrete limitation.

## N/A Rules

N/A requires affirmative architecture evidence, such as:

- the relevant component or dependency is absent;
- the project exposes no applicable interface or operation;
- the dimension belongs to an external component outside the supplied source;
- a library has no authentication or endpoint-authorization responsibility.

Text-search or analyzer zero results may support an N/A decision but cannot establish it alone.

D1 is normally applicable because parsers, interpreters, query builders, templates, or command construction can exist outside web applications. D2 and D3 may be N/A for libraries without identity or access-control responsibilities.

## Coverage Tracks

### Sink-Driven: D1, D4, D5, D6

Enumerate relevant sensitive-operation families, review discovered candidates, and trace attacker influence or prove the path safe.

Evidence includes:

- candidate source and discovery method
- reviewed versus unresolved candidates
- complete or broken data-flow boundaries
- effective sanitization or allowlisting

### Control-Driven: D3, D9

Enumerate sensitive operations and verify effective authorization, ownership, state transitions, concurrency controls, and replay or idempotency behavior.

```text
endpoint_review_rate = reviewed sensitive operations / discovered sensitive operations
```

The rate describes scope; it does not replace evidence.

### Configuration-Driven: D2, D7, D8, D10

Identify active configuration, secrets, policies, build inputs, and resolved dependencies. Verify effective runtime behavior where source alone is ambiguous.

## D1: Injection

Can attacker-controlled data influence SQL, commands, expressions, templates, LDAP, XML/XPath, NoSQL, HTML, or another interpreter?

Review dynamic query or expression construction, shell boundaries, output context, and project-specific wrappers.

## D2: Authentication

Can identity establishment, credential recovery, session creation, token validation, expiration, or MFA be bypassed or weakened?

Trace the full active authentication chain and its configuration.

## D3: Authorization

Does every sensitive operation enforce role, tenant, ownership, and object-level access after authentication?

Compare related read, create, update, delete, export, and batch operations.

## D4: Deserialization and Parsing

Can untrusted serialized, polymorphic, XML, YAML, binary, or custom protocol data instantiate dangerous types or trigger external resolution?

Verify the actual parser configuration and accepted input boundary.

## D5: File Operations

Can external input influence file names, paths, archives, temporary files, uploads, downloads, permissions, or symbolic links?

Trace normalized paths to the final filesystem operation.

## D6: Server-Side Requests

Can external input influence outbound URLs, hosts, redirects, callbacks, imports, previews, JDBC URLs, or resource fetches?

Verify protocol, host, resolved IP, redirect, and DNS-rebinding controls where applicable.

## D7: Cryptography and Secrets

Are security-sensitive keys, randomness, algorithms, modes, nonces, signatures, certificates, and password hashes used safely?

Distinguish security use from checksums, fixtures, and non-production examples.

## D8: Security Configuration

Do active production settings expose debug behavior, management endpoints, permissive CORS, unsafe headers, verbose errors, or default credentials?

Resolve configuration precedence before reporting a setting.

## D9: Business Logic and Concurrency

Can workflows be skipped, replayed, raced, reordered, mass-assigned, or manipulated through quantities, states, or identifiers?

Review complete state transitions and data-layer enforcement for the most consequential workflows.

## D10: Supply Chain and Build Security

Are dependencies resolved and pinned, advisories checked, build scripts trusted, and package sources controlled?

Do not claim a current CVE without a current advisory source or project scanner result.

## Mode Requirements

### Quick

- Review the highest-risk applicable dimensions.
- Report dimensions not reviewed or only sampled.
- Do not claim complete coverage from a percentage target.

### Full

- Assign every dimension `✅`, `⚠️`, or `N/A`; `❌` blocks a final full report.
- D1-D3 unresolved areas must be explicit limitations.
- Critical and High candidates require validation or remain unresolved.

## Coverage Summary

```text
| Dimension | Status | Candidates reviewed | Evidence or limitation |
|-----------|--------|---------------------|------------------------|
| D1 | ✅/⚠️/❌/N/A | {reviewed}/{discovered} | {summary} |
...
| D10 | ✅/⚠️/❌/N/A | {reviewed}/{discovered} | {summary} |
```
