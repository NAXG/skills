# Rust Web Security Cheat Sheet

> Version scope: Actix-web 4.x, Axum 0.7+, Rocket 0.5+ | Load condition: Cargo.toml contains actix-web/axum/rocket

## Security Configuration Pitfalls

| Pitfall | Risk | Detection Signal |
|---------|------|------------------|
| Cors::permissive() | CORS wide open | Actix allows all |
| allow_any_origin + supports_credentials | Credential theft | Dangerous combination |
| validate_exp = false | JWT never expires | jsonwebtoken configuration |
| Json\<serde_json::Value\> | Missing validation | Generic type without schema |
| unwrap()/expect() in handler | DoS/panic | Request triggers panic |
| unsafe block | Memory safety violation | Breaks Rust safety guarantees |
| Arc\<Mutex\> TOCTOU | Race condition | Lock released before operation |

## Sink Mapping

| Framework API | Sink Type | Notes |
|---------------|-----------|-------|
| `sqlx::query(&format!("SELECT...{}", var))` | SQL | format! concatenation |
| `diesel::sql_query(format!(...))` | SQL | Same as above |
| `Statement::from_string(format!(...))` | SQL | sea-orm concatenation |
| `NamedFile::open(format!("./uploads/{}", var))` | Path traversal | Path concatenation |
| `tokio::fs::read(format!(...))` | Path traversal | Same as above |
| `reqwest::get(&user_url)` | SSRF | URL controllable |
| `unsafe { ... }` | Memory safety | Requires manual review |
| `std::mem::transmute` | Memory safety | Type conversion |
| `from_raw_parts` | Memory safety | Pointer operations |

## Candidate Discovery

Use the APIs, framework signals, and non-obvious pitfalls in this module as candidate anchors. Prefer language-aware analysis, expand to project-specific wrappers, read each candidate in context, then load the relevant domain module for validation. Matches and zero results are not security conclusions.
