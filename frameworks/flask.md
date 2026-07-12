# Flask Security Cheat Sheet

> Version scope: Flask 2.x/3.x, Werkzeug | Load condition: flask import or app.run detected

## Security Configuration Pitfalls

| Pitfall | Risk | Detection Signal |
|---------|------|------------------|
| debug=True in production | RCE (Werkzeug debugger PIN computable) | `app.run(debug=True)` |
| SECRET_KEY hardcoded/weak | Session forgery/CSRF bypass | `secret_key = 'super_secret'` |
| SECRET_KEY = os.urandom(16) | Sessions invalidated on restart | Different key generated each time |
| PickleSerializer session | RCE (combined with SECRET_KEY leakage) | `SESSION_SERIALIZER = PickleSerializer` |
| No CSRFProtect | CSRF | Not using Flask-WTF |
| CORS wide open | Cross-origin attack | `CORS(app)` with no arguments |
| SESSION_COOKIE_SECURE=False | Cookie hijacking | Transmitted over HTTP |

## Sink Mapping

| Framework API | Sink Type | Notes |
|---------------|-----------|-------|
| `render_template_string(f"...{var}")` | SSTI (Critical) | User input enters template |
| `render_template(user_input)` | SSTI | User controls template name |
| `Markup(f"...{var}")` | XSS | Bypasses escaping |
| `|safe` template filter | XSS | Bypasses escaping |
| `return f'<h1>{var}</h1>'` | XSS | Directly returns HTML |
| `db.engine.execute(f"...{var}")` | SQL | String concatenation |
| `text(f"...{var}")` | SQL | SQLAlchemy text concatenation |
| `os.system(f"...{var}")` | Command injection | Shell execution |
| `subprocess.run(cmd, shell=True)` | Command injection | shell=True |
| `send_file(f"/uploads/{var}")` | Path traversal | secure_filename not used |
| `requests.get(user_url)` | SSRF | URL not validated |
| `redirect(request.args['next'])` | Open redirect | Target not validated |

## Candidate Discovery

Use the APIs, framework signals, and non-obvious pitfalls in this module as candidate anchors. Prefer language-aware analysis, expand to project-specific wrappers, read each candidate in context, then load the relevant domain module for validation. Matches and zero results are not security conclusions.
