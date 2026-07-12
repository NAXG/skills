# Laravel Security Cheat Sheet

> Version scope: Laravel 8.x-11.x | Load condition: artisan or composer.json contains laravel

## Security Configuration Pitfalls

| Pitfall | Risk | Detection Signal |
|---------|------|------------------|
| APP_DEBUG=true in production | Information disclosure/stack traces/config | `APP_DEBUG=true` in `.env` |
| APP_KEY leakage | Deserialization RCE | .env leaked or exposed via debug page |
| .env not in .gitignore | Credential leakage | `/.env` accessible via HTTP |
| CSRF $except too broad | CSRF | `$except = ['*']` |
| Mass Assignment without $fillable | Privilege escalation/data tampering | `::create($request->all())` |
| {!! $var !!} output | XSS | Blade unescaped |
| dd()/dump() not cleaned up | Information disclosure | Debug output in production |

## Sink Mapping

| Framework API | Sink Type | Notes |
|---------------|-----------|-------|
| `User::create($request->all())` | Mass Assignment | Fields not restricted |
| `->fill($request->input())` | Mass Assignment | Same as above |
| `DB::select("..." . $var)` | SQL | Raw concatenation |
| `whereRaw("..." . $var)` | SQL | Raw method concatenation |
| `orderByRaw($request->input())` | SQL | Sort injection |
| `unserialize($input)` | Deserialization RCE | POP chain |
| `{!! $userInput !!}` | XSS | Blade unescaped |
| `Blade::render($userTemplate)` | SSTI (Critical) | User controls template |
| `Storage::get($request->input())` | Path traversal | File path controllable |
| `include($request->input())` | File inclusion (Critical) | LFI/RFI |
| `Http::get($request->input())` | SSRF | URL controllable |
| `exec($var)` / `shell_exec($var)` | Command injection | Shell execution |
| `redirect($request->input())` | Open redirect | Target not validated |
| `simplexml_load_string($input)` | XXE | External entities |

## Candidate Discovery

Use the APIs, framework signals, and non-obvious pitfalls in this module as candidate anchors. Prefer language-aware analysis, expand to project-specific wrappers, read each candidate in context, then load the relevant domain module for validation. Matches and zero results are not security conclusions.
