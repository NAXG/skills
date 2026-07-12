# Django Security Cheat Sheet

> Version scope: Django 3.x/4.x/5.x, DRF | Load condition: manage.py or settings.py detected

## Security Configuration Pitfalls

| Pitfall | Risk | Detection Signal |
|---------|------|------------------|
| DEBUG=True in production | Information disclosure/stack traces/config | `DEBUG = True` |
| ALLOWED_HOSTS=['*'] | Host header attack | `ALLOWED_HOSTS = ['*']` |
| SECRET_KEY hardcoded/weak | Session forgery | `SECRET_KEY = 'django-insecure-'` |
| CsrfViewMiddleware commented out | CSRF | Missing from middleware list |
| debug_toolbar in production | Information disclosure | `INSTALLED_APPS` contains `debug_toolbar` |
| SESSION_COOKIE_SECURE=False | Cookie hijacking | Session transmitted over HTTP |
| Default admin path | Enumeration/brute force | `path('admin/', admin.site.urls)` |
| ORM filter(**dict) | Lookup injection | Controllable parameter names -> `__contains`, `__regex` |
| Double formatting SSTI | SECRET_KEY leakage | `% name` followed by `.format(user=)` |

## Sink Mapping

| Framework API | Sink Type | Notes |
|---------------|-----------|-------|
| `.raw(f"...{var}")` | SQL | String-concatenated raw SQL |
| `.extra(where=[f"..."])` | SQL | where parameter concatenation |
| `RawSQL(f"...")` | SQL | Annotation expression concatenation |
| `cursor.execute("..." % var)` | SQL | Format string concatenation |
| `.filter(**user_dict)` | Lookup injection | Controllable parameter names |
| `mark_safe(user_input)` | XSS | Bypasses auto-escaping |
| `|safe` template filter | XSS | Same as above |
| `{% autoescape off %}` | XSS | Disables auto-escaping |
| `HttpResponse("..." % var)` | XSS | Direct HTML concatenation |
| `render_template_string` equivalent | SSTI | Format string `{user.password}` |
| `redirect(request.GET['next'])` | Open redirect | Target not validated |
| `os.path.join(dir, filename)` | Path traversal | FileResponse filename not sanitized |

## Candidate Discovery

Use the APIs, framework signals, and non-obvious pitfalls in this module as candidate anchors. Prefer language-aware analysis, expand to project-specific wrappers, read each candidate in context, then load the relevant domain module for validation. Matches and zero results are not security conclusions.
