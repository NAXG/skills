# Module Routing

Load only the modules that match the project and current attack surface.

## Contents

- Module ownership
- Language routing
- Framework routing
- Domain routing
- Selection procedure

## Module Ownership

- `languages/`: language-specific sources, sinks, runtime behavior, and uncommon APIs
- `frameworks/`: framework routing, middleware, configuration, ORM, template, and authorization behavior
- `domains/`: vulnerability conditions, defense validation, bypass boundaries, and reporting focus

Generic vulnerability guidance belongs in a domain module. Language and framework modules retain only behavior specific to that technology.

## Language Routing

| Language evidence | Module |
|-------------------|--------|
| Java build files or source | `languages/java.md` |
| Python manifests or source | `languages/python.md` |
| PHP manifests or source | `languages/php.md` |
| Go modules or source | `languages/go.md` |
| JavaScript or TypeScript manifests/source | `languages/javascript.md` |
| C# project files or source | `languages/dotnet.md` |
| C or C++ build/source files | `languages/c_cpp.md` |
| Ruby gems or source | `languages/ruby.md` |
| Rust Cargo manifests or source | `languages/rust.md` |

Load `languages/java-advanced.md` only when the project uses deserialization, JNDI, XML parsing, expression engines, reflection, polymorphic typing, or dynamic SQL that requires deeper Java-specific analysis.

## Framework Routing

| Framework evidence | Module |
|--------------------|--------|
| Spring Boot or Spring Security | `frameworks/spring.md` |
| MyBatis or MyBatis-Plus | `frameworks/mybatis_security.md` |
| Servlet, JSP, or Struts | `frameworks/java_web_framework.md` |
| Django | `frameworks/django.md` |
| Flask | `frameworks/flask.md` |
| FastAPI | `frameworks/fastapi.md` |
| Gin | `frameworks/gin.md` |
| Express | `frameworks/express.md` |
| Koa | `frameworks/koa.md` |
| NestJS or Fastify | `frameworks/nest_fastify.md` |
| Laravel | `frameworks/laravel.md` |
| Rails | `frameworks/rails.md` |
| ASP.NET Core | `frameworks/dotnet.md` |
| Actix, Axum, or Rocket | `frameworks/rust_web.md` |

Require concrete dependency, configuration, import, annotation, or routing evidence. Do not load a framework module from weak naming similarity alone.

## Domain Routing

| Attack surface | Module |
|----------------|--------|
| SQL or query construction | `domains/sql-injection.md` |
| Process or shell execution | `domains/command-injection.md` |
| HTML, templates, or browser DOM output | `domains/xss.md` |
| Login, credentials, sessions, tokens, or MFA | `domains/authentication.md` |
| Roles, policies, tenants, ownership, or resource access | `domains/authorization.md` |
| Upload, download, archive, path, or filesystem operations | `domains/file-operations.md` |
| Outbound requests, callbacks, imports, or previews | `domains/ssrf.md` |
| Object, XML, YAML, or binary parsing | `domains/deserialization.md` |
| REST, GraphQL, or gRPC API behavior | `domains/api-security.md` |
| Encryption, hashing, signing, randomness, or secrets | `domains/cryptography.md` |
| LLM, RAG, tool-use, or agent workflows | `domains/llm-security.md` |
| Concurrent state, transactions, locks, or idempotency | `domains/race-conditions.md` |

Load a domain module when reconnaissance or candidate discovery finds the corresponding attack surface. Authentication and authorization modules are normally required for web applications with protected resources.

## Selection Procedure

1. Identify languages and frameworks from concrete project evidence.
2. Load the matching language and framework modules.
3. Build the attack-surface inventory.
4. Load only domain modules that apply to discovered components or controls.
5. Add an advanced module when a candidate requires technology-specific boundary knowledge.
6. Stop loading modules when they no longer change candidate discovery or validation.

Module loading is not coverage. Coverage comes from reviewed project evidence.
