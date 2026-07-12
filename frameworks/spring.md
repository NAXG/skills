# Spring Security Cheat Sheet

> Version scope: Spring Boot 2.x/3.x, Spring Security, Spring Data | Load condition: pom.xml contains spring-boot

## Security Configuration Pitfalls

| Pitfall | Risk | Detection Signal |
|---------|------|------------------|
| Actuator exposes all endpoints | Information disclosure/RCE | `management.endpoints.web.exposure.include: "*"` |
| Actuator env shows values | Credential leakage | `show-values: ALWAYS` |
| Exposed Gateway actuator controls | Internal route mutation or sensitive operations | `endpoint.gateway.enabled: true` plus reachable management endpoints |
| CSRF globally disabled | CSRF | `csrf().disable()` |
| permitAll overuse | Authentication bypass | `antMatchers("/**").permitAll()` |
| Security filter chain ordering | Authentication bypass | Broader rules placed before strict rules |
| @PreAuthorize concatenation | SpEL injection | `@PreAuthorize("hasRole('" + var + "')")` |
| Jackson enableDefaultTyping | Deserialization RCE | `enableDefaultTyping()` |
| @JsonTypeInfo(use=Id.CLASS) | Deserialization RCE | Allows arbitrary class instantiation |
| show-sql/include-stacktrace | Information disclosure | `show-sql=true`, `include-stacktrace=always` |
| Static resource `file:` locations | Path exposure or traversal | `addResourceLocations("file:")` |
| @DataScope annotation | SQL injection | `${params.dataScope}` concatenation in AOP |

## Sink Mapping

| Framework API | Sink Type | Notes |
|---------------|-----------|-------|
| `SpelExpressionParser.parseExpression()` | SpEL injection | User input enters expression |
| `@Value("#{...}")` | SpEL injection | `#{}` is SpEL, `${}` is property placeholder |
| `JdbcTemplate.query(String sql)` | SQL | First parameter can be concatenated |
| `entityManager.createQuery(String)` | HQL | String-concatenated HQL |
| `@Query(value = "..." + var)` | SQL/HQL | Concatenation in annotation |
| `RestTemplate.getForObject(url)` | SSRF | url from user input |
| `WebClient.create(url)` | SSRF | Same as above |
| `getOriginalFilename() + transferTo()` | Path traversal | Filename not sanitized |
| `DocumentBuilderFactory.newInstance()` | XXE | External entities not disabled |
| `"redirect:" + userInput` | Open redirect | Return value concatenation |
| `Jwts.parser().parse()` | JWT bypass | No setSigningKey |

## Candidate Discovery

Use the APIs, framework signals, and non-obvious pitfalls in this module as candidate anchors. Prefer language-aware analysis, expand to project-specific wrappers, read each candidate in context, then load the relevant domain module for validation. Matches and zero results are not security conclusions.
