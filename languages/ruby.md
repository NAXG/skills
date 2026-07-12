# Ruby/Rails Security Audit

> Ruby/Rails security audit module | See references/agent-contract.md for methodology
> Applicable to: Ruby on Rails, Sinatra, Hanami

---

## Sources (User Input Points)

| Framework | API |
|-----------|-----|
| Rails | `params[:name]`, `request.headers["X-Header"]`, `cookies[:session]`, `request.body` |
| Sinatra | `params[:name]`, `request.env["HTTP_X_HEADER"]` |

## Sinks (Dangerous Functions)

| Sink Type | Vulnerability | CWE | Dangerous Functions |
|-----------|--------------|-----|---------------------|
| Command Execution | Command Injection | 78 | `` `cmd` ``, `system`, `exec`, `%x()`, `Open3`, `IO.popen` |
| Code Execution | Code Injection | 94 | `eval`, `instance_eval`, `class_eval`, `send` |
| SQL Execution | SQL Injection | 89 | `where("... #{}")`, `find_by_sql`, `order()` |
| Deserialization | RCE | 502 | `Marshal.load`, `YAML.load`, `Oj.load` |
| File Operations | Path Traversal | 22 | `send_file`, `File.read`, `IO.read` |
| HTTP Requests | SSRF | 918 | `Net::HTTP`, `open-uri`, `HTTParty`, `Faraday` |
| Template Injection | SSTI | 97 | `ERB.new(input).result` |
| XSS | XSS | 79 | `raw`, `html_safe`, `<%==` |

---

## Ruby/Rails Specific Dangerous Patterns

### send / public_send Dynamic Method Invocation
```ruby
# 危险: 用户可控方法名
object.send(params[:method], params[:arg])  # 可调用任何方法包括 private
object.public_send(params[:method])         # 稍安全但仍可调用 system 等
```

### ERB Template Injection
```ruby
# 危险: 用户输入作为模板
ERB.new(user_input).result(binding)  # RCE! binding 暴露上下文
```

### YAML.load (Unsafe by Default in Ruby < 3.1)
```ruby
YAML.load(data)       # 危险: 允许任意对象实例化
YAML.safe_load(data)  # 安全: 只允许基本类型
# Ruby 3.1+ YAML.load 默认使用 safe_load 行为
```

### Rails SQL Injection Hidden Spots
```ruby
# 危险: order/pluck/reorder 接受字符串
User.order(params[:sort])              # SQL注入
User.where("name LIKE '%#{q}%'")       # 字符串插值
User.find_by_sql("SELECT * FROM users WHERE id = #{id}")

# 安全
User.order(Arel.sql(sanitized))  # 但 Arel.sql 本身不消毒
User.where("name LIKE ?", "%#{q}%")
```

### html_safe / raw XSS
```ruby
# 危险: 标记字符串为安全，绕过 Rails 自动转义
raw(user_input)               # XSS
user_input.html_safe          # XSS
content_tag(:div, user_input.html_safe)

# ERB 中
<%= raw @user_input %>        # XSS
<%== @user_input %>           # XSS (等价于 raw)
```

### Mass Assignment
```ruby
# 危险: permit 过于宽松
params.require(:user).permit!  # 允许所有参数
params.require(:user).permit(:name, :email, :admin)  # admin 可被篡改

# 安全: 只允许必要字段
params.require(:user).permit(:name, :email)
```

---

## Candidate Discovery

Use the APIs, framework signals, and non-obvious pitfalls in this module as candidate anchors. Prefer language-aware analysis, expand to project-specific wrappers, read each candidate in context, then load the relevant domain module for validation. Matches and zero results are not security conclusions.
