# PHP Security Audit

> PHP security audit module | See references/agent-contract.md for methodology
> Applicable to: PHP, Laravel, Symfony, WordPress, ThinkPHP

---

## Sources (User Input Points)

| Category | API |
|----------|-----|
| Superglobals | `$_GET`, `$_POST`, `$_REQUEST`, `$_COOKIE`, `$_FILES`, `$_SERVER` |
| Input Stream | `file_get_contents('php://input')` |
| Server Variables | `$_SERVER['HTTP_*']`, `$_SERVER['PHP_SELF']`, `$_SERVER['REQUEST_URI']` |

## Sinks (Dangerous Functions)

| Sink Type | Vulnerability | CWE | Dangerous Functions |
|-----------|--------------|-----|---------------------|
| Code Execution | RCE | 94 | `eval`, `assert` (PHP<7.2), `create_function`, `preg_replace(/e)` |
| Command Execution | Command Injection | 78 | `system`, `exec`, `passthru`, `shell_exec`, `` ` `` , `popen`, `proc_open` |
| Callback Execution | RCE | 94 | `call_user_func`, `array_map`, `array_filter`, `usort` |
| SQL Execution | SQL Injection | 89 | `mysqli_query`, `->query()`, `DB::raw` |
| File Inclusion | LFI/RFI | 98 | `include`, `require`, `include_once`, `require_once` |
| Deserialization | RCE | 502 | `unserialize` |
| File Operations | Path Traversal | 22 | `file_get_contents`, `fopen`, `readfile`, `unlink` |
| File Write | WebShell | 94 | `file_put_contents`, `fwrite` |
| HTTP Requests | SSRF | 918 | `file_get_contents(http)`, `curl_exec`, `Guzzle` |

---

## PHP Specific Dangerous Patterns

### Variable Overwrite
```php
extract($_GET);          // 将 GET 参数注册为变量，可覆盖 $admin 等
parse_str($query);       // 无第二参数时同上
$$key = $value;          // foreach + 可变变量
```

### Weak Type Comparison
```php
"0e123" == "0e456"       // true (科学计数法都为0)
"1abc" == 1              // true
in_array("1abc", [0,1])  // true (无第三参数)
strcmp([], "password")   // 0 (数组绕过)
```

### PHP Pseudo-Protocols
| Protocol | Purpose | Configuration Requirement |
|----------|---------|--------------------------|
| `php://filter` | Read source code (base64 encoded) | None |
| `php://input` | Read raw POST data | allow_url_include=On |
| `data://` | Data stream execution | allow_url_include=On |
| `phar://` | Trigger deserialization | None |

### Phar Deserialization (Often Overlooked)
The following functions can trigger deserialization when accepting the `phar://` protocol:
`file_exists`, `is_file`, `is_dir`, `filesize`, `file_get_contents`, `fopen`, `include`

### escapeshellarg + escapeshellcmd Combination Vulnerability
```php
$ep = escapeshellarg($param);    // '127.0.0.1'\'' -v -d a=1'
$eep = escapeshellcmd($ep);      // 单引号逃逸，可注入额外参数
```

### filter_var Bypass
```php
filter_var("javascript://alert(1)", FILTER_VALIDATE_URL);  // true
```

### Deserialization (Merged from php_deserialization.md)

Magic method trigger chain: `__wakeup` → `__destruct` → `__toString` → `__call` → `__get` → `__invoke`

Version-specific `__wakeup` behavior must be checked against the resolved PHP runtime and current advisories.

---

## Candidate Discovery

Use the APIs, framework signals, and non-obvious pitfalls in this module as candidate anchors. Prefer language-aware analysis, expand to project-specific wrappers, read each candidate in context, then load the relevant domain module for validation. Matches and zero results are not security conclusions.
