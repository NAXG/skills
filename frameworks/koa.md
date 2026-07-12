# Koa Security Cheat Sheet

> Version scope: Koa 2.x | Load condition: package.json contains koa

## Security Configuration Pitfalls

| Pitfall | Risk | Detection Signal |
|---------|------|------------------|
| Incorrect middleware order | Security bypass | Routes placed before helmet/cors/auth |
| Not using koa-helmet | Missing security headers | No helmet middleware |
| CORS origin='*' | Cross-origin attack | `cors({origin: '*'})` |
| CORS reflects Origin | Credential theft | `origin: ctx => ctx.headers.origin` |
| bodyParser default configuration | Prototype pollution | No __proto__ filtering |
| No CSRF middleware | CSRF | Koa has no built-in CSRF |
| Error stack leakage | Information disclosure | `ctx.body = err.stack` |

## Sink Mapping

| Framework API | Sink Type | Notes |
|---------------|-----------|-------|
| `Object.assign(obj, ctx.request.body)` | Prototype pollution | `__proto__` injection |
| `_.merge(obj, ctx.request.body)` | Prototype pollution | Same as above |
| `User.findOne(ctx.query)` | NoSQL injection | `{$ne: null}` bypass |
| `exec(\`...${ctx.query.host}\`)` | Command injection | Shell execution |
| `fs.readFile(path.join(dir, ctx.query.file))` | Path traversal | Path not validated |
| `axios.get(ctx.query.url)` | SSRF | URL controllable |
| `jwt.decode(token)` | JWT bypass | Signature not verified (not verify) |
| `ctx.redirect(ctx.query.url)` | Open redirect | Target not validated |

## Candidate Discovery

Use the APIs, framework signals, and non-obvious pitfalls in this module as candidate anchors. Prefer language-aware analysis, expand to project-specific wrappers, read each candidate in context, then load the relevant domain module for validation. Matches and zero results are not security conclusions.
