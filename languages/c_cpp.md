# C/C++ Security Audit

> C/C++ security audit module | See references/agent-contract.md for methodology
> Applicable to: C, C++, embedded systems, systems programming

---

## Sinks (Dangerous Functions)

| Sink Type | Vulnerability | CWE | Dangerous Functions |
|-----------|--------------|-----|---------------------|
| Buffer Overflow | Stack/Heap Overflow | 120/122 | `strcpy`, `sprintf`, `gets`, `strcat`, `scanf` |
| Format String | Information Leak/Write | 134 | `printf(user_input)`, `syslog(user_input)` |
| Integer Overflow | Buffer Issues | 190/191 | `malloc(size + 1)` when size=SIZE_MAX |
| Command Execution | Command Injection | 78 | `system`, `popen`, `exec*` |
| Use After Free | UAF | 416 | `free(ptr); ptr->field` |
| Double Free | Heap Corruption | 415 | `free(ptr); free(ptr)` |
| Race Condition | TOCTOU | 362 | `access()` + `open()` |
| Memory Leak | DoS | 401 | `malloc` without `free` |

---

## C/C++ Specific Dangerous Patterns

### Dangerous Functions → Safe Alternatives

| Dangerous | Safe Alternative | Notes |
|-----------|-----------------|-------|
| `strcpy` | `strncpy` / `strlcpy` | Length-limited |
| `sprintf` | `snprintf` | Buffer size limited |
| `gets` | `fgets` | Removed in C11 |
| `strcat` | `strncat` / `strlcat` | Length-limited |
| `scanf` | `fgets` + `sscanf` | Input length limited |
| `malloc(n*m)` | `calloc(n, m)` | Automatic overflow detection |

### Off-by-one Errors
```c
char buf[10];
for (int i = 0; i <= 10; i++)  // 应为 < 10
    buf[i] = data[i];
```

### TOCTOU (Time-of-Check-Time-of-Use)
```c
if (access(filename, R_OK) == 0) {  // 检查
    fd = open(filename, O_RDONLY);    // 使用 (符号链接可能已被替换)
}
```

### Uninitialized Variables
```c
int *ptr;         // 未初始化
if (condition)
    ptr = malloc(size);
*ptr = value;     // condition 为 false 时 ptr 未初始化
```

---

## Candidate Discovery

Use the APIs, framework signals, and non-obvious pitfalls in this module as candidate anchors. Prefer language-aware analysis, expand to project-specific wrappers, read each candidate in context, then load the relevant domain module for validation. Matches and zero results are not security conclusions.

## Secure Compilation Options Check

| Option | Compiler Flag | Description |
|--------|--------------|-------------|
| Stack Canary | `-fstack-protector-all` | Stack overflow detection |
| ASLR | `-fPIE -pie` | Address Space Layout Randomization |
| NX | `-z noexecstack` | Non-executable stack |
| RELRO | `-z relro -z now` | GOT write protection |
| Fortify | `-D_FORTIFY_SOURCE=2` | Enhanced buffer function checks |
| CFI | `-fsanitize=cfi` | Control Flow Integrity |
| SafeStack | `-fsanitize=safe-stack` | Stack isolation |

Detection: `checksec --file=binary` or `readelf -l binary | grep STACK`

---
