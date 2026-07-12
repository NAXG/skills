# FastAPI Security Cheat Sheet

> Version scope: FastAPI 0.100+, Starlette, SQLAlchemy | Load condition: fastapi import detected

## Security Configuration Pitfalls

| Pitfall | Risk | Detection Signal |
|---------|------|------------------|
| Endpoint without Depends(auth) | Missing authentication | Route without auth dependency |
| Parameter type is dict | Validation bypass | `def f(data: dict)` without schema |
| No response_model | Sensitive field leakage | Returns ORM object containing password_hash |
| CORSMiddleware allow_origins=["*"] | Cross-origin attack | CORS wide open |
| BackgroundTasks with user input | RCE | `add_task(os.system, cmd)` |

## Sink Mapping

| Framework API | Sink Type | Notes |
|---------------|-----------|-------|
| `db.execute(f"...{var}")` | SQL | SQLAlchemy concatenation |
| `text(f"...{var}")` | SQL | SQLAlchemy text concatenation |
| `BackgroundTasks.add_task(os.system, var)` | Command injection | Background task |
| `open(f"/uploads/{file.filename}")` | Path traversal | Filename not sanitized |
| `def f(data: dict)` | Validation bypass | No Pydantic schema |

## Candidate Discovery

Use the APIs, framework signals, and non-obvious pitfalls in this module as candidate anchors. Prefer language-aware analysis, expand to project-specific wrappers, read each candidate in context, then load the relevant domain module for validation. Matches and zero results are not security conclusions.
