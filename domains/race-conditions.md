# Race Condition Security Audit Module

> Loaded when the project has concurrent operation scenarios (multi-threaded/async/distributed)

## TOCTOU (Time-of-Check to Time-of-Use)

- [ ] Are check + operation within the same transaction/lock
- [ ] File system: `access()` followed by `open()` (file may be replaced/symlink attack in between)
- [ ] Database: SELECT then UPDATE (without `SELECT FOR UPDATE`)
- [ ] Balance/inventory check then deduction (may be consumed by another request in between)

## Concurrent Data Structure Safety

- [ ] Non-thread-safe collections used in multi-threaded context: Java `HashMap`/`ArrayList`/`SimpleDateFormat`, Go `map` concurrent read/write
- [ ] Global variables/singletons accessed concurrently without synchronization
- [ ] Concurrent read/write to cache

### Language-Specific Pitfalls
- **Java**: Concurrent `HashMap` put causes infinite loop (Java 7) or data loss; `SimpleDateFormat` is not thread-safe, use `DateTimeFormatter` instead
- **Go**: Concurrent `map` read/write causes panic; use `sync.RWMutex` or `sync.Map`
- **Python**: GIL does not guarantee atomicity of compound operations; `counter += 1` is still read-modify-write

## Distributed Race Conditions

- [ ] Is the distributed lock implementation correct (Redis SETNX + expiration + renewal + fencing token)
- [ ] Lock renewal: lock expires after task timeout, another instance acquires lock causing dual writes
- [ ] Is message queue consumption idempotent (same message may be delivered multiple times)
- [ ] Optimistic lock version check (`@Version` / `WHERE version = ?`)

## Async & File System Race Conditions

- [ ] Is Promise/Future exception handling complete
- [ ] Goroutine leaks (Go: goroutines without exit conditions)
- [ ] Is temporary file creation secure (`mkstemp` vs `tmpnam`)

## Candidate Discovery

Use the APIs, framework signals, and non-obvious pitfalls in this module as candidate anchors. Prefer language-aware analysis when available, expand to project-specific wrappers, read each candidate in context, and do not treat matches or zero results as security conclusions.

## Cross-References

- Related domain modules: domains/authentication.md (login race conditions/double submit), domains/file-operations.md (TOCTOU file race conditions)
