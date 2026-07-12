# Go Security Audit

> Go security audit module | See references/agent-contract.md for methodology
> Applicable to: Go, Gin, Echo, Fiber, net/http, fasthttp

---

## Sources (User Input Points)

| Framework | API |
|-----------|-----|
| net/http | `r.URL.Query().Get()`, `r.FormValue()`, `r.Header.Get()`, `r.Cookie()` |
| Gin | `c.Query()`, `c.PostForm()`, `c.Param()`, `c.GetHeader()` |
| Echo | `c.QueryParam()`, `c.FormValue()`, `c.Param()` |

## Sinks (Dangerous Functions)

| Sink Type | Vulnerability | CWE | Gosec | Dangerous Functions |
|-----------|--------------|-----|-------|---------------------|
| SQL Execution | SQL Injection | 89 | G201/G202 | `db.Query(fmt.Sprintf(...))` |
| Command Execution | Command Injection | 78 | G204 | `exec.Command("sh", "-c", cmd)` |
| File Operations | Path Traversal | 22 | G304/G305 | `os.Open(userPath)`, `zip.OpenReader` |
| HTTP Requests | SSRF | 918 | G107 | `http.Get(userURL)` |
| Templates | XSS/SSTI | 79 | G203 | `template.HTML()`, `text/template` |

---

## Go Specific Dangerous Patterns

### text/template vs html/template
```go
import "text/template"   // 无自动 HTML 转义，XSS 风险
import "html/template"   // 自动转义，但以下仍危险:
template.HTML(userInput)  // 显式标记为安全，绕过转义
template.JS(userInput)
template.CSS(userInput)
```

### filepath.Join Does Not Prevent Path Traversal
```go
filepath.Join("/uploads", "../../etc/passwd")  // = "/etc/passwd"
// 必须验证最终路径在目标目录内
```

### Goroutine Concurrency Safety (Merged from go_security.md)
```go
// 危险: 并发读写 map (DATA RACE)
var cache = make(map[string]string)
// Go map 不是线程安全的，并发读写会 panic

// 危险: 无缓冲 channel 导致 goroutine 泄漏
ch := make(chan int)
go func() { ch <- result }()  // 无人接收则永久阻塞
```

### strconv.Atoi Integer Overflow
```go
size, _ := strconv.Atoi(input)
smallSize := int16(size)  // 65536 → 0，溢出!
```

### pprof Exposure
```go
import _ "net/http/pprof"  // 自动暴露 /debug/pprof
```

---

## Candidate Discovery

Use the APIs, framework signals, and non-obvious pitfalls in this module as candidate anchors. Prefer language-aware analysis, expand to project-specific wrappers, read each candidate in context, then load the relevant domain module for validation. Matches and zero results are not security conclusions.
