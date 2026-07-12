# ASP.NET Core Security Cheat Sheet

> Version scope: ASP.NET Core 6/7/8, Blazor, Minimal APIs | Load condition: .csproj contains Microsoft.AspNetCore

## Security Configuration Pitfalls

| Pitfall | Risk | Detection Signal |
|---------|------|------------------|
| [IgnoreAntiforgeryToken] | CSRF bypass | State-modifying endpoint skips validation |
| [AllowAnonymous] overrides [Authorize] | Authentication bypass | Annotated on sensitive actions |
| Minimal API without RequireAuthorization | Authentication bypass | `MapGet/MapPost` without authorization |
| FallbackPolicy not set | Default allows anonymous | Unannotated endpoints accessible |
| TypeNameHandling.All/Auto | Deserialization RCE | Newtonsoft.Json configuration |
| BinaryFormatter | Deserialization RCE | Deprecated but still used in legacy code |
| AllowAnyOrigin + AllowCredentials | CORS configuration conflict | Credential theft |
| SetIsOriginAllowed(_ => true) | CORS wide open | Dynamically allows all origins |
| UseDeveloperExceptionPage in production | Information disclosure | Stack trace/source code leakage |
| Blazor MarkupString | XSS | Equivalent to Html.Raw |
| Hardcoded keys in appsettings.json | Credential leakage | ConnectionStrings with passwords |

## Sink Mapping

| Framework API | Sink Type | Notes |
|---------------|-----------|-------|
| `FromSqlRaw("..." + var)` | SQL | EF Core raw concatenation |
| `ExecuteSqlRaw("..." + var)` | SQL | EF Core execute concatenation |
| `connection.Query("..." + var)` | SQL | Dapper concatenation |
| `new SqlCommand("..." + var)` | SQL | ADO.NET concatenation |
| `Html.Raw(userInput)` | XSS | Razor unescaped |
| `(MarkupString)userInput` | XSS | Blazor unescaped |
| `PhysicalFile(path + var)` | Path traversal | File download |
| `BinaryFormatter.Deserialize()` | Deserialization RCE | |
| `TypeNameHandling.All` | Deserialization RCE | Newtonsoft polymorphic |

## Candidate Discovery

Use the APIs, framework signals, and non-obvious pitfalls in this module as candidate anchors. Prefer language-aware analysis, expand to project-specific wrappers, read each candidate in context, then load the relevant domain module for validation. Matches and zero results are not security conclusions.
