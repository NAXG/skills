# Python Security Audit

> Python security audit module | See references/agent-contract.md for methodology
> Applicable to: Python 2.x/3.x, Flask, Django, FastAPI, Tornado

---

## Sources (User Input Points)

| Framework | API |
|-----------|-----|
| Flask | `request.args`, `request.form`, `request.json`, `request.files`, `request.headers`, `request.cookies` |
| Django | `request.GET`, `request.POST`, `request.body`, `request.META`, `request.FILES` |
| FastAPI | Function parameters (Query/Path/Body/Header/Cookie) |

## Sinks (Dangerous Functions)

| Sink Type | Vulnerability | CWE | Dangerous Functions |
|-----------|--------------|-----|---------------------|
| Command Execution | Command Injection | 78 | `os.system`, `subprocess` (shell=True), `os.popen` |
| Code Execution | Code Injection | 94 | `eval`, `exec`, `compile`, `__import__` |
| SQL Execution | SQL Injection | 89 | `cursor.execute` (concatenation), `raw()`, `extra()` |
| File Operations | Path Traversal | 22 | `open()`, `send_file`, `os.path.join` |
| Deserialization | RCE | 502 | `pickle.load`, `yaml.load`, `jsonpickle.decode` |
| Template Engine | SSTI | 97 | `render_template_string`, `Template().render` |
| HTTP Requests | SSRF | 918 | `requests.get`, `urllib.urlopen`, `httpx` |

---

## Python Specific Dangerous Patterns

### f-string / format Injection
```python
# 危险: 用户输入作为格式化模板
user_input.format(**locals())  # 可泄露局部变量
f"{user_input}"                # f-string 本身安全，但双重格式化危险

# Django 双重格式化
template = "Hello %s" % user_input  # user_input = "{settings.SECRET_KEY}"
template.format(settings=settings)  # 泄露 SECRET_KEY
```

### yaml.load Must Specify SafeLoader
```python
# 危险
yaml.load(data)                    # 默认 FullLoader，RCE
yaml.load(data, Loader=yaml.Loader)  # FullLoader，RCE

# 安全
yaml.safe_load(data)               # 等价于 SafeLoader
yaml.load(data, Loader=yaml.SafeLoader)
```

### Django filter(**dict) Parameter Name Injection
```python
# 危险: 用户可控字段名
User.objects.filter(**request.GET.dict())
# 攻击: ?password__startswith=a → 逐字符猜测密码
```

### Deserialization (Merged from python_deserialization.md)

| Library | Dangerous Function | Exploitation Difficulty | Notes |
|---------|-------------------|------------------------|-------|
| pickle | `pickle.load/loads/Unpickler` | Very Low | `__reduce__` direct execution |
| PyYAML | `yaml.load` (not SafeLoader) | Very Low | `!!python/object/apply:` |
| jsonpickle | `jsonpickle.decode` | Low | Similar to pickle |
| shelve | `shelve.open` | Low | Uses pickle underneath |
| marshal | `marshal.load` | Medium | Can execute bytecode |
| dill | `dill.load/loads` | Very Low | Extended pickle |

---

## Candidate Discovery

Use the APIs, framework signals, and non-obvious pitfalls in this module as candidate anchors. Prefer language-aware analysis, expand to project-specific wrappers, read each candidate in context, then load the relevant domain module for validation. Matches and zero results are not security conclusions.
