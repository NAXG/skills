# Java Security Audit

> Java security audit main module | See references/agent-contract.md for methodology

## Sub-modules

| Module | Purpose | Load Condition |
|--------|---------|----------------|
| **java.md** (this file) | Java-specific sources, sinks, and candidate anchors | Always loaded |
| **java-advanced.md** | Deserialization/JNDI/XXE/Script engines/Fastjson/Practical patterns | When related dependencies or code patterns detected |

---

## Sources (User Input Points)

| Category | API |
|----------|-----|
| HTTP Parameters | `request.getParameter()`, `@RequestParam`, `@PathVariable` |
| Request Body | `@RequestBody`, `request.getInputStream()` |
| HTTP Headers | `request.getHeader()`, `@RequestHeader`, `@CookieValue` |
| File Uploads | `MultipartFile.getOriginalFilename()`, `MultipartFile.getInputStream()` |

## Sinks (Dangerous Functions)

| Sink Type | Vulnerability | CWE | Dangerous Functions |
|-----------|--------------|-----|---------------------|
| SQL Execution | SQL Injection | 89 | `Statement.execute`, MyBatis `${}` |
| Command Execution | Command Injection | 78 | `Runtime.exec`, `ProcessBuilder` |
| Deserialization | RCE | 502 | `readObject`, `JSON.parse`, `Yaml.load` |
| XML Parsing | XXE | 611 | `DocumentBuilder.parse`, `SAXParser.parse` |
| HTTP Requests | SSRF | 918 | `RestTemplate`, `HttpClient`, `OkHttpClient` |
| File Operations | Path Traversal | 22 | `new File()`, `FileInputStream`, `Paths.get` |
| Expression Engines | RCE | 917 | `SpelExpressionParser`, `MVEL.eval`, `OgnlUtil` |
| HTML Output | XSS | 79 | `response.getWriter().write` |
| JNDI | RCE | 74 | `InitialContext.lookup()` |

## Candidate Discovery

Use the APIs, framework signals, and non-obvious pitfalls in this module as candidate anchors. Prefer language-aware analysis, expand to project-specific wrappers, read each candidate in context, then load the relevant domain module for validation. Matches and zero results are not security conclusions.
