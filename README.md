# ThreadLine

帮助经常用 AI 学习、推进实际项目的人跨会话继续学习，连接目标、已有认知、当前知识缺口、能力证据、到期复测与下一步。

外部 AI 会话（GPT / Claude / Codex / Cursor）挂载 MCP 与教学契约负责学习前认知探测、教学解释、练习反馈与自然语言录入；Site 作为状态与决策控制面，保存可查看、可纠错的计划、知识缺口、学习证据、复测状态与动态接续建议；Notion 用于长篇笔记和稳定成果。用户可以在“学习档案”中检查系统记住了什么，并修正错误记录。

## 当前状态

项目采用 **Spec-Driven / AI Agent-Driven** 结构组织，已完成完整 PRD、架构决策记录（ADR）、机器可读 JSON Schema 与 MCP 契约、黄金验收测试集及可移植教学 Skill；应用源码待按 [原子工作包](specs/tasks/p0-p2-work-packages.md) 分阶段实现。

## 仓库结构导览

```text
ThreadLine/
├── AGENTS.md / CLAUDE.md          # 编码 Agent 入口契约、渐进式读取路由与领域不变量
├── docs/
│   ├── prd/                       # 人类可读权威需求规格（总 PRD + 01~04 扩展规格）
│   └── adr/                       # 关键架构决策记录（控制面边界、形成性与总结性评估隔离）
├── specs/
│   ├── schemas/                   # 核心领域对象与规范枚举 JSON Schema
│   ├── mcp/                       # 6 个 MCP 工具的输入输出契约与服务端保障
│   ├── fixtures/                  # RSI 100 分量表 + HCCL 自适应闭环可执行黄金验收数据
│   └── tasks/                     # P0–P2 编码 Agent 原子工作包拆解与预留源码目录约定
├── skills/
│   └── threadline-tutor/          # 产品运行期技能：供外部学习 AI 挂载的探测与反迎合教学契约
├── .agents/skills/
│   └── spec-and-contract-check/   # 开发期技能：供编码 Agent 执行契约同步与不变量核查
└── scripts/
    └── verify_repo.py             # 零依赖自检脚本（链接、表格、Schema、Skill 与黄金样例校验）
```

## 产品与契约文档索引

| 文档 / 契约 | 用途 |
| --- | --- |
| [总 PRD](docs/prd/PRD.md) | 产品范围、反馈闭环主要流程、五页信息层级、学习档案、MCP 工具与分期验收。 |
| [01 调研与设计依据](docs/prd/01-assessment-research.md) | 领域能力追踪与自适应学习反馈闭环的跨学科研究依据、设计取舍与待验证假设。 |
| [02 领域能力追踪 PRD](docs/prd/02-research-maturity-prd.md) | 领域基准、计划目标、概念掌握四层级协调、证据判定、自评与能力异议。 |
| [03 评分与数据契约](docs/prd/03-scoring-and-data-spec.md) | 评分口径、知识缺口与延迟复测状态、辅助等级门控、接口一致性、纠错生效与验收条件。 |
| [04 RSI 基准与验收样例](docs/prd/04-rsi-benchmark-fixture.md) | RSI 领域的 100 分量表、40 分计划、HCCL 跨计划反馈闭环补充样例及预期状态变化。 |
| [ADR 0001](docs/adr/0001-control-plane-over-chat-shell.md) · [ADR 0002](docs/adr/0002-formative-summative-separation.md) | 为什么采用无聊天壳控制面架构，以及为什么严格隔离日常学习反馈与正式 `V/F/U` 计分。 |
| [领域实体 Schema](specs/schemas/domain-entities.schema.json) · [MCP 契约](specs/mcp/threadline-mcp-tools.json) | 面向编码 Agent 的精确字段命名、状态枚举与工具读写接口定义。 |
| [黄金验收测试集](specs/fixtures/rsi-hccl-golden.fixture.json) · [实施工作包](specs/tasks/p0-p2-work-packages.md) | 可直接驱动 TDD 验收的结构化测试数据，以及 `WP-P0-01` 至 `WP-P2-03` 开发路线。 |
| [外部学习教练 Skill](skills/threadline-tutor/SKILL.md) | 挂载到外部 AI 会话的教学行为协议（三态认知探测、反迎合点评、辅助等级如实申报）。 |

## 开发与校验入口

编码 Agent 开始工作前先阅读 [AGENTS.md](AGENTS.md)，按任务加载最小必要规格，并在提交前运行完整性校验：

```bash
python3 scripts/verify_repo.py
```
