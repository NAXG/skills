# Delegated Output Recovery

Use this procedure when delegated output lacks `===AGENT_RESULT_END===` or ends inside a finding.

## Recovery

1. Preserve only complete discovery records and complete findings.
2. Discard partial findings and unsupported coverage claims.
3. Mark affected dimensions `⚠️` and record the missing scope.
4. Continue the missing work in the main thread or issue one narrower independent assignment.
5. If the narrower assignment also truncates, stop delegating that scope and record the limitation.

## Prevention

- Ask for concise evidence rather than raw code dumps.
- Group repeated occurrences by root cause.
- Return verified high-impact findings before low-priority observations.
- Split independent attack surfaces rather than one large assignment.

Recovered content never receives higher confidence than the complete evidence supports.
