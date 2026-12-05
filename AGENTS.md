# ThreadLine — AI Agent Guide

ThreadLine 是个人跨会话自适应学习的**状态、证据与接续控制面**（MCP Control Plane + 极简开放学习者模型 Web 工作台）。外部 AI 会话负责认知探测、教学解释与练习反馈；ThreadLine 维护计划、学习事实、知识缺口、能力证据、延迟复测排期与可编辑的学习档案。当前仓库采用 **Spec-Driven Development（规格与契约驱动开发）** 结构，应用源码待按工作包启动实现。

## 1. 仓库地图与渐进式上下文读取（Progressive Disclosure）

不要一次性读取全部文件，按任务类型加载最小必要上下文：

| 任务类型 | 必读文件（按顺序） |
| --- | --- |
| 理解整体产品范围、流程、五页 UI 与分期 | [docs/prd/PRD.md](docs/prd/PRD.md) → [docs/adr/0001-control-plane-over-chat-shell.md](docs/adr/0001-control-plane-over-chat-shell.md) |
| 实现或修改数据结构、MCP 工具与状态流转 | [specs/schemas/domain-entities.schema.json](specs/schemas/domain-entities.schema.json) → [specs/mcp/threadline-mcp-tools.json](specs/mcp/threadline-mcp-tools.json) |
| 涉及概念四层级、延迟复测、100 分基准与纠错一致性 | [docs/prd/02-research-maturity-prd.md](docs/prd/02-research-maturity-prd.md) → [docs/prd/03-scoring-and-data-spec.md](docs/prd/03-scoring-and-data-spec.md) → [docs/adr/0002-formative-summative-separation.md](docs/adr/0002-formative-summative-separation.md) |
| 编写测试或核对验收结果 | [docs/prd/04-rsi-benchmark-fixture.md](docs/prd/04-rsi-benchmark-fixture.md) → [specs/fixtures/rsi-hccl-golden.fixture.json](specs/fixtures/rsi-hccl-golden.fixture.json) |
| 查阅学术依据与待试用验证假设 | [docs/prd/01-assessment-research.md](docs/prd/01-assessment-research.md) |
| 按阶段启动编码实施（`WP-P0-01`..`WP-P2-03`） | [specs/tasks/p0-p2-work-packages.md](specs/tasks/p0-p2-work-packages.md) + [.agents/skills/spec-and-contract-check/SKILL.md](.agents/skills/spec-and-contract-check/SKILL.md) |
| 调试或分发外部学习会话教学协议 | [skills/threadline-tutor/SKILL.md](skills/threadline-tutor/SKILL.md) |

所需需求与契约均在仓库中，不以原聊天或私人文档链接作为开发前提。

## 2. 核心实施不变量（Non-Negotiable Invariants）

- **分阶段推进**：按 `P0 → P1 → P2` 原子工作包（见 [p0-p2-work-packages.md](specs/tasks/p0-p2-work-packages.md)）实施；学习档案与基础反馈接续属于 P0，不依赖完整 100 分量表或全局知识图谱。
- **不建封闭聊天壳、不增冗余页面**：不实现内嵌教学聊天框；学习反馈、知识缺口与微复测融入既有五页（`今日 / 计划 / 学习档案 / 知识 / 周报` 及 P1 `领域`），零手工日常维护表单。
- **单一权威源与防回流**：学习档案、知识页、领域页与 MCP 接续读取复用同一份权威记录。更正、撤回、停用或删除推进 `archive_revision` 并写入 `SourceExclusion`，旧来源重提取和过期任务不能恢复已排除结论。
- **防迎合辅助等级门控**：`assistance_level` 为 `scaffolded`（分步引导）或 `answer_revealed`（看答案复述）时，服务端强制将表现深度限高为 `recognition`，禁止升级独立掌握层级或关闭待验证缺口。
- **双强度巩固与计分隔离**：同日无提示通过先标 `provisional_same_day`（缺口为 `remediated_pending_delay_check`），须经跨日无辅助验证或独立产物验证才升为 `consolidated_delayed`（缺口 `resolved`）。勾选任务、编辑文案、确认档案表述和日常不等价口头微复测均不直接增减正式 `V/F/U` 分数（日常微复测失误仅标 `建议复核`）。
- **保主线动态接续**：动态接续只组织本次会话下一步与限时复测（默认 ≤20% 时长），不得静默增删或改期用户已确认的计划任务；非阻塞缺口归入带 `reopen_trigger` 的暂缓支线。
- **数据脱敏**：样例中的分值与记录为演示数据，开发及测试仅使用公开或合成数据。

## 3. 变更同步与自检命令（Definition of Done）

1. 修改需求时，同步更新受影响的 `docs/prd/`、`specs/schemas/`、`specs/mcp/` 与 `specs/fixtures/`，并通过 Git 历史保留版本。
2. 每次提交前必须运行仓库完整性自检并确保零报错：
   ```bash
   python3 scripts/verify_repo.py
   ```
