# JavaScript/Node.js Security Audit

> JavaScript/Node.js security audit module | See references/agent-contract.md for methodology
> Applicable to: Express, Koa, Fastify, Next.js, Nest.js

---

## Sources (User Input Points)

| Framework | API |
|-----------|-----|
| Express | `req.query`, `req.body`, `req.params`, `req.headers`, `req.cookies`, `req.files` |
| Koa | `ctx.query`, `ctx.request.body`, `ctx.params`, `ctx.headers`, `ctx.cookies` |
| Fastify | `request.query`, `request.body`, `request.params`, `request.headers` |

## Sinks (Dangerous Functions)

| Sink Type | Vulnerability | CWE | Dangerous Functions |
|-----------|--------------|-----|---------------------|
| Code Execution | Code Injection | 94 | `eval`, `Function()`, `vm.run*`, `setTimeout/setInterval` (string) |
| Command Execution | Command Injection | 78 | `child_process.exec`, `shelljs.exec` |
| SQL Execution | SQL Injection | 89 | `connection.query` (concatenation) |
| File Operations | Path Traversal | 22 | `fs.readFile`, `fs.writeFile`, `res.sendFile` |
| Prototype Pollution | Prototype Pollution | 1321 | `Object.assign`, `_.merge`, `$.extend` |
| NoSQL Injection | NoSQL Injection | 943 | `collection.find({user: req.body.user})` |
| Template Injection | SSTI | 97 | `ejs.render`, `pug.render`, `nunjucks.renderString` |

---

## JavaScript/Node.js Specific Dangerous Patterns

### Prototype Pollution
```javascript
// 危险: 递归合并用户输入到对象
_.merge(target, userInput)     // {"__proto__": {"isAdmin": true}}
Object.assign(target, source)  // 浅拷贝也可污染
$.extend(true, target, source) // jQuery 深拷贝

// 危险: 自定义 merge 未过滤 __proto__/constructor
for (let key in source) { target[key] = source[key]; }
```

### NoSQL Injection (MongoDB)
```javascript
// 危险: 直接将 req.body 作为查询条件
User.find({ user: req.body.user, pass: req.body.pass })
// 攻击: {"user":"admin","pass":{"$ne":""}} → 绕过密码

// 危险: $where 运算符
User.find({ $where: "this.name == '" + name + "'" })
```

### ReDoS (Regular Expression Denial of Service)
```javascript
// 危险模式: 嵌套量词 + 回溯
/(a+)+$/        // 指数级回溯
/([a-zA-Z]+)*$/ // 同上
/(a|a)*$/       // 交替 + 重复
```

### Unsafe require/import
```javascript
// 危险: 动态 require 用户输入
require(req.query.module)   // 任意模块加载
import(userInput)           // 动态 import
```

---

## Candidate Discovery

Use the APIs, framework signals, and non-obvious pitfalls in this module as candidate anchors. Prefer language-aware analysis, expand to project-specific wrappers, read each candidate in context, then load the relevant domain module for validation. Matches and zero results are not security conclusions.
