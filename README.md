# code-audit

[中文文档](README_CN.md)

Cross-platform Agent Skill for authorized white-box security audits. It discovers candidate attack paths, reads the relevant code, traces external influence through security controls, and reports only evidence-backed findings.

The Skill follows the [Agent Skills](https://agentskills.io/) format and can be used by compatible clients such as Codex and Claude Code.

## Design

The audit follows this sequence:

```text
Architecture and dependency inventory
  -> entry points and security controls
  -> candidate Source/Sink discovery
  -> code and data-flow review
  -> defense and reachability validation
  -> concise report
```

Text search, Semgrep, AST tools, and other analyzers are discovery aids. A match is not a vulnerability, and zero matches do not prove that a vulnerability class is absent.

## Modes

| Mode | Behavior |
|------|----------|
| `quick` | One-pass attack-surface review focused on the highest-risk reachable candidates. |
| `full` | Every applicable D1-D10 dimension is reviewed, important findings are validated, and targeted rounds address material gaps. |

Clients may accept the mode as part of the request, for example:

```text
Run a quick security audit of this repository.
Run a full code audit and review authentication and authorization first.
```

## Evidence Model

Every confirmed finding identifies:

- attacker-controlled source or security decision entry
- relevant propagation and security controls
- security-sensitive sink or impact point
- code path and line evidence
- exploitation preconditions
- bounded impact
- safe reproduction or feasibility evidence for Critical and High findings

Analyzer hits that cannot be reviewed remain unresolved candidates and appear only in audit limitations.

## Coverage

The Skill uses an internal D1-D10 coverage matrix:

1. Injection
2. Authentication
3. Authorization
4. Deserialization and parsing
5. File operations
6. Server-side requests
7. Cryptography and secrets
8. Security configuration
9. Business logic and concurrency
10. Supply chain and build security

This matrix overlaps with OWASP categories but is not a formal OWASP certification claim.

## Supported Technology Modules

- Languages: Java, Python, PHP, Go, JavaScript/TypeScript, C#/.NET, C/C++, Ruby, Rust
- Frameworks: Spring, MyBatis, Servlet/JSP/Struts, Django, Flask, FastAPI, Gin, Express, Koa, NestJS/Fastify, Laravel, Rails, ASP.NET Core, Actix/Axum/Rocket
- Domains: SQL injection, command injection, XSS, authentication, authorization, file operations, SSRF, deserialization, API security, cryptography, LLM security, race conditions

Modules contain technology-specific anchors and validation gotchas rather than executable regular-expression catalogs.

## Optional Tools

- Python 3 for bundled validation and Semgrep parsing scripts
- Semgrep when the project has a configuration or an explicitly selected rule set
- language-aware analyzers, dependency scanners, and parallel Agents when available

No optional tool is required to complete an audit. Missing capabilities are recorded as limitations and direct code inspection is used as the fallback.

## Validation

```bash
python3 scripts/validate_skill.py
python3 -m unittest discover -s tests -v
```

Behavior and trigger eval definitions are in `evals/`. External smoke targets are pinned and manual; they are not part of the default test run.

## Structure

```text
code-audit/
├── SKILL.md
├── references/
├── languages/
├── frameworks/
├── domains/
├── scripts/
├── tests/
└── evals/
```

## Security and Authorization

Use this Skill only for code and environments you are authorized to assess. It does not require destructive exploitation or weaponized payloads to validate a finding.

## License

MIT
