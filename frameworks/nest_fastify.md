# NestJS / Fastify Security Cheat Sheet

> Version scope: NestJS 9+, Fastify 4+ | Load condition: @nestjs/core or fastify detected

## Security Configuration Pitfalls

| Pitfall | Risk | Detection Signal |
|---------|------|------------------|
| @Public() bypasses global Guard | Authentication bypass | Sensitive endpoint annotated with @Public |
| Incorrect Guard order | Authorization bypass | RolesGuard placed before JwtAuthGuard |
| WebSocket Gateway without Guard | Unauthenticated WS | `@WebSocketGateway` without `@UseGuards` |
| ValidationPipe not globally enabled | Input not validated | main.ts missing useGlobalPipes |
| ValidationPipe without whitelist | Mass Assignment | Extra fields not filtered |
| enableCors() with no arguments | CORS wide open | Default allows all origins |
| JWT secret hardcoded/weak | JWT forgery | `secret: 'secret'` |
| JWT without expiresIn | Token never expires | sign() without expiration config |
| trustProxy: true | IP spoofing | Fastify trusts all proxies |
| Fastify multipart without limits | DoS | No file size limit |
| Entity returned directly | Sensitive field leakage | Returns entity containing password |

## Sink Mapping

| Framework API | Sink Type | Notes |
|---------------|-----------|-------|
| `.query(\`...${var}\`)` | SQL | TypeORM raw concatenation |
| `.find(req.body)` | NoSQL injection | MongoDB `{$gt:""}` |
| `FileInterceptor('file')` without fileFilter | Arbitrary upload | No type restriction |
| `join(path, file.originalname)` | Path traversal | Filename not sanitized |
| `error.stack` returned to client | Information disclosure | InternalServerErrorException |

## Candidate Discovery

Use the APIs, framework signals, and non-obvious pitfalls in this module as candidate anchors. Prefer language-aware analysis, expand to project-specific wrappers, read each candidate in context, then load the relevant domain module for validation. Matches and zero results are not security conclusions.
