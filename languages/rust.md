# Rust Security Audit

> Rust security audit module | See references/agent-contract.md for methodology
> Applicable to: Actix-web, Axum, Rocket, Tonic (gRPC), Tauri

---

## Sinks (Dangerous Functions)

| Sink Type | Vulnerability | CWE | Dangerous Functions |
|-----------|--------------|-----|---------------------|
| unsafe Code | Memory Safety | 787 | `unsafe {}`, `unsafe fn`, `unsafe impl` |
| Command Execution | Command Injection | 78 | `Command::new`, `std::process` |
| SQL Execution | SQL Injection | 89 | `query` + `format!` |
| File Operations | Path Traversal | 22 | `fs::read`, `File::open` |
| FFI | Memory Safety | 787 | `extern "C"`, `libc::` |
| Deserialization | Logic Vulnerabilities | 502 | `serde_json::from_str` (custom Deserialize) |

---

## Rust Specific Dangerous Patterns

### unsafe Code Blocks
```rust
unsafe {
    // 绕过 Rust 所有安全保证
    // 裸指针解引用、FFI 调用、可变静态变量
    let ptr = 0x12345 as *const i32;
    println!("{}", *ptr);  // 未定义行为
}
```

### FFI Boundaries (All FFI Calls Are unsafe)
```rust
extern "C" {
    fn external_func(buf: *mut u8, len: usize);  // C 函数不受 Rust 内存安全保护
}
```

### Tauri Desktop Application Specifics
```rust
// 危险: 前端可调用后端命令
#[tauri::command]
fn read_file(path: String) -> String {  // 路径未验证
    std::fs::read_to_string(path).unwrap()
}

// 危险: allowlist 过宽
// tauri.conf.json: "allowlist": { "all": true }
```

### format! Macro SQL Injection
```rust
// 危险
let query = format!("SELECT * FROM users WHERE name = '{}'", name);
sqlx::query(&query).fetch_all(&pool).await?;

// 安全
sqlx::query("SELECT * FROM users WHERE name = $1")
    .bind(&name)
    .fetch_all(&pool).await?;
```

---

## Candidate Discovery

Use the APIs, framework signals, and non-obvious pitfalls in this module as candidate anchors. Prefer language-aware analysis, expand to project-specific wrappers, read each candidate in context, then load the relevant domain module for validation. Matches and zero results are not security conclusions.
