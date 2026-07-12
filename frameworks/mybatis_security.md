# MyBatis Security Cheat Sheet

> Version scope: MyBatis 3.x, MyBatis-Plus | Load condition: mybatis configuration or *Mapper.xml detected

## Security Configuration Pitfalls

| Pitfall | Risk | Detection Signal |
|---------|------|------------------|
| `${}` in WHERE/AND/OR | SQL injection (Critical) | `WHERE name = '${name}'` |
| `${}` in ORDER BY | Blind injection (High) | `ORDER BY ${sortColumn}` |
| `${}` in LIKE | SQL injection | `LIKE '%${name}%'` |
| `${}` in table/column names | SQL injection (Critical) | `FROM ${tableName}` |
| `${}` in `<if>/<when>` | Hidden injection | Injection only triggered when condition is met |
| `${}` in `<foreach>` | SQL injection | Concatenation inside loop body |
| MyBatis-Plus apply() concatenation | SQL injection | `.apply("..." + var)` |
| MyBatis-Plus last() concatenation | SQL injection | `.last("LIMIT " + var)` |
| @SelectProvider string concatenation | SQL injection | `"SELECT..." + var` in Provider class |
| Java-layer StringBuilder building SQL | Indirect injection | Concatenated then passed into `${condition}` |

Core: `#{}` = PreparedStatement parameter binding (safe), `${}` = direct string substitution (dangerous)

## Sink Mapping

| Framework API | Sink Type | Notes |
|---------------|-----------|-------|
| XML `${param}` | SQL injection | Direct string substitution |
| `wrapper.apply("..." + var)` | SQL injection | MyBatis-Plus SQL fragment concatenation |
| `wrapper.last("..." + var)` | SQL injection | Appends arbitrary SQL |
| `wrapper.having("..." + var)` | SQL injection | HAVING concatenation |
| `wrapper.exists("..." + var)` | SQL injection | Subquery concatenation |
| `wrapper.orderByAsc(userInput)` | SQL injection | User-controllable sort field |
| `@SelectProvider` / `@UpdateProvider` | SQL injection | Provider method concatenation |

## Candidate Discovery

Use the APIs, framework signals, and non-obvious pitfalls in this module as candidate anchors. Prefer language-aware analysis, expand to project-specific wrappers, read each candidate in context, then load the relevant domain module for validation. Matches and zero results are not security conclusions.
