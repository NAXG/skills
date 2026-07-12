# Express Security Cheat Sheet

> Version scope: Express 4.x/5.x, Node.js | Load condition: package.json contains express

## Security Configuration Pitfalls

| Pitfall | Risk | Detection Signal |
|---------|------|------------------|
| Not using helmet | Missing security headers | No `helmet()` middleware |
| CORS default wide open | Cross-origin attack | `cors()` with no arguments / `origin: '*'` |
| CORS reflects Origin | Credential theft | `callback(null, origin)` + credentials |
| Weak session secret | Session forgery | `secret: 'keyboard cat'` |
| Cookie secure=false | Cookie hijacking | Session cookie transmitted over HTTP |
| Incorrect middleware order | Security bypass | Routes placed before security middleware |
| Error stack leakage | Information disclosure | `err.stack` returned to client |

## Sink Mapping

| Framework API | Sink Type | Notes |
|---------------|-----------|-------|
| `exec(cmd)` / `spawn("sh","-c",cmd)` | Command injection | shell=true |
| `User.findOne({...req.body})` | NoSQL injection | `{$gt:""}` bypass |
| `_.merge(obj, req.body)` | Prototype pollution | `__proto__` injection |
| `Object.assign(obj, req.body)` | Prototype pollution | Same as above |
| `res.sendFile(path+input)` | Path traversal | path.basename not used |
| `<%- var %>` (EJS) | XSS | Unescaped output |
| `{{{var}}}` (Handlebars) | XSS | Triple braces unescaped |
| `!{var}` (Pug) | XSS | Unescaped output |
| `eval()` / `Function()` | Code injection | User input execution |

## Candidate Discovery

Use the APIs, framework signals, and non-obvious pitfalls in this module as candidate anchors. Prefer language-aware analysis, expand to project-specific wrappers, read each candidate in context, then load the relevant domain module for validation. Matches and zero results are not security conclusions.
