# code-audit

[English](README.md)

用于授权白盒安全审计的跨平台 Agent Skill。它先发现候选攻击路径，再读取相关代码、追踪外部输入与安全控制，最终只报告有实际证据支持的漏洞。

本 Skill 遵循 [Agent Skills](https://agentskills.io/) 格式，可供 Codex、Claude Code 等兼容客户端使用。

## 设计

审计流程为：

```text
架构与依赖清单
  -> 入口点和安全控制
  -> Source/Sink 候选发现
  -> 代码与数据流审查
  -> 防护和可达性验证
  -> 精简报告
```

文本搜索、Semgrep、AST 工具和其他分析器只用于发现候选。命中不是漏洞，零命中也不能证明某类漏洞不存在。

## 模式

| 模式 | 行为 |
|------|------|
| `quick` | 单轮攻击面审查，优先检查影响最高且可达的候选路径。 |
| `full` | 审查所有适用的 D1-D10 维度、验证重要发现，并针对关键缺口增加定向轮次。 |

请求示例：

```text
对这个仓库执行 quick 安全审计。
执行 full 代码审计，并优先检查认证和授权。
```

## 证据模型

每个确认漏洞都必须包含：

- 攻击者可控 Source 或安全决策入口
- 相关传播路径和安全控制
- 安全敏感 Sink 或影响点
- 实际代码路径和行号证据
- 利用前提
- 有边界的影响说明
- Critical/High 的安全复现或可利用性证明

无法完成代码审查的分析器命中属于未解决候选，只能写入审计局限性。

## 覆盖矩阵

Skill 使用内部 D1-D10 覆盖模型：

1. 注入
2. 认证
3. 授权
4. 反序列化与解析
5. 文件操作
6. 服务端请求
7. 密码学与密钥
8. 安全配置
9. 业务逻辑与并发
10. 供应链与构建安全

该矩阵与 OWASP 分类存在映射关系，但不代表正式的 OWASP 认证。

## 技术模块

- 语言：Java、Python、PHP、Go、JavaScript/TypeScript、C#/.NET、C/C++、Ruby、Rust
- 框架：Spring、MyBatis、Servlet/JSP/Struts、Django、Flask、FastAPI、Gin、Express、Koa、NestJS/Fastify、Laravel、Rails、ASP.NET Core、Actix/Axum/Rocket
- 安全域：SQL 注入、命令注入、XSS、认证、授权、文件操作、SSRF、反序列化、API 安全、密码学、LLM 安全、竞态条件

模块保留技术特有的语义锚点和验证陷阱，不再维护可直接执行的正则规则目录。

## 可选工具

- Python 3：运行结构校验和 Semgrep 结果解析脚本
- Semgrep：项目已有配置或明确选择规则集时使用
- 可用的语言分析器、依赖扫描器和并行 Agent

任何可选工具缺失都不会阻止审计；Skill 会记录局限性并回退到直接代码审查。

## 校验

```bash
python3 scripts/validate_skill.py
python3 -m unittest discover -s tests -v
```

触发和行为评测定义位于 `evals/`。外部 smoke 项目已经固定提交，仅用于手动验证，不属于默认测试。

## 目录结构

```text
code-audit/
├── SKILL.md
├── references/
├── languages/
├── frameworks/
├── domains/
├── scripts/
├── tests/
└── evals/
```

## 安全和授权

仅对你有权审计的代码和环境使用本 Skill。验证漏洞不要求执行破坏性利用或生成武器化载荷。

## 许可证

MIT
