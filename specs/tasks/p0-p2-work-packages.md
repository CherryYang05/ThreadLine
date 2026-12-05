# ThreadLine 编码 Agent 实施蓝图与原子工作包（P0–P2）

本文件为编码 Agent（Codex / Claude Code / Antigravity / Cursor）提供开始编写代码时的**标准目录约定**与**原子工作包拆解**。在未收到明确开发指令前，仓库仅保留规格与契约；启动开发时严格按以下结构与工作包推进。

---

## 1. 预留源码目录约定（启动实现时创建）

采用轻量 Monorepo 结构，确保核心状态与评分逻辑完全独立于 UI 框架与传输层，便于纯内存快速执行黄金验收测试：

```text
ThreadLine/
├── packages/
│   ├── core/                  # 纯领域逻辑层（零 UI 依赖）：实体存储接口、辅助等级门控、巩固状态机、动态接续仲裁器、V/F/U 评分与版本纠错引擎
│   └── mcp-server/            # MCP 协议适配层：暴露 specs/mcp/threadline-mcp-tools.json 定义的 6 个工具，复用 packages/core
├── apps/
│   └── web/                   # 极简五页 Web 工作台（今日、计划、学习档案、知识、周报，及 P1 领域页），与 mcp-server 共用鉴权与 core 服务
└── tests/
    └── golden/                # 加载 specs/fixtures/rsi-hccl-golden.fixture.json 的端到端契约验收测试
```

---

## 2. 原子工作包拆解（Work Packages）

每个工作包均可独立分配给单个 Agent 会话执行并验收，后缀标注对应的 [03-scoring-and-data-spec.md](../../docs/prd/03-scoring-and-data-spec.md) 最小验收编号（`AC-01`–`AC-19`）。

### P0：执行、学习档案与基础自适应接续闭环

| 工作包 ID | 范围与交付物 | 输入契约 | 必过验收项 |
| --- | --- | --- | --- |
| `WP-P0-01` | **存储底座、乐观锁版本控制与来源排除墓碑**：实现 `Plan / PlanTask / Activity / Evidence / LearningGap / SelfStatement / ArchiveRevision / SourceExclusion` 存储与幂等批次事务。 | [domain-entities.schema.json](../schemas/domain-entities.schema.json) | `AC-04`, `AC-13`, `AC-14`, `AC-15` |
| `WP-P0-02` | **诊断反馈蒸馏、辅助等级门控与巩固状态机**：实现 `assistance_level` 强制限高（`scaffolded / answer_revealed -> recognition`）、`LearningGap` 按签名归并演化、同日 `provisional_same_day` 到跨日 `consolidated_delayed` 流转。 | [PRD.md](../../docs/prd/PRD.md) §4B/4D, [03](../../docs/prd/03-scoring-and-data-spec.md) | `AC-01`, `AC-10`, `AC-16`, `AC-17` |
| `WP-P0-03` | **五级动态接续仲裁器与三态探测入口（基础版）**：实现预算裁剪（复测槽 ≤20% 且 ≤15 分钟）、阻塞缺口优先插队、非阻塞支线暂缓（带 `reopen_trigger`）、停止条件检测及 `skipped_by_probe` 免修状态。 | [PRD.md](../../docs/prd/PRD.md) §4C, [threadline-mcp-tools.json](../mcp/threadline-mcp-tools.json) | `AC-08`, `AC-18` |
| `WP-P0-04` | **MCP 服务端与教学契约集成**：对接 `get_continuation_brief`、`commit_session_outcome`、`query_learning_archive`、`propose_or_commit_plan`、`revise_archive_record`、`get_or_save_weekly_report`。 | [threadline-mcp-tools.json](../mcp/threadline-mcp-tools.json), [threadline-tutor](../../skills/threadline-tutor/SKILL.md) | `AC-04`, `AC-08`, `AC-13`, `AC-19` |
| `WP-P0-05` | **极简五页 Web 工作台与 JSON 导入导出**：实现 `今日`（含推荐依据与微复测胶囊）、`计划`、`学习档案`（含缺口一键撤回/纠错/历史）、`知识`（基础列表视图）与 `周报`（Asia/Shanghai 自然周查询与导出）。 | [PRD.md](../../docs/prd/PRD.md) §4E/4F/§5 | `AC-01`, `AC-07`, `AC-09`, `AC-14`, `AC-15` |

### P1：跨计划概念图谱与 100 分领域能力追踪

| 工作包 ID | 范围与交付物 | 输入契约 | 必过验收项 |
| --- | --- | --- | --- |
| `WP-P1-01` | **概念别名归并、带出处一跳关系图与图谱迁移探测**：实现 `prerequisite / implements / uses / compares / related` 边管理；沿一跳边自动激活跨计划 `bridge_probe` 先验锚点与局部图/等价关系列表。 | [PRD.md](../../docs/prd/PRD.md) §4D, [03](../../docs/prd/03-scoring-and-data-spec.md) | `AC-06`, `AC-09`, `AC-18` |
| `WP-P1-02` | **多轮动态稳定期与高阶实操隐式包含刷新**：实现 `S_new = min(60, round(max(S, Δt) * M))` 动态间隔及沿已核验 `prerequisite / implements / uses` 边的底层概念自动刷新。 | [03-scoring-and-data-spec.md](../../docs/prd/03-scoring-and-data-spec.md) | `AC-05`, `AC-17`, `AC-19` |
| `WP-P1-03` | **领域基准量表、`V/F/U` 判定引擎与计分隔离防火墙**：实现 `BenchmarkStandard`、`JudgmentEvent`、能力异议（待复核权重）、日常微复测波动（仅标 `建议复核` 不扣 `V`）与正式可比复测，走通 RSI + HCCL 黄金测试集。 | [02](../../docs/prd/02-research-maturity-prd.md), [03](../../docs/prd/03-scoring-and-data-spec.md), [rsi-hccl-golden.fixture.json](../fixtures/rsi-hccl-golden.fixture.json) | `AC-02`, `AC-03`, `AC-05`, `AC-06`, `AC-11`, `AC-12`, `AC-19` |

### P2：稳定自动化与体验深化

| 工作包 ID | 范围与交付物 | 输入契约 | 必过验收项 |
| --- | --- | --- | --- |
| `WP-P2-01` | **Notion 页面绑定与容错同步**：保存 Notion 页面 ID、链接与同步状态，失败单独重试且不阻塞日常读写。 | [PRD.md](../../docs/prd/PRD.md) §3/§7/§8 | P2 Notion 容错验收 |
| `WP-P2-02` | **独立授权定时周报与历史对话筛选导入**：验证无浏览器后台运行幂等性、来源排除过滤与试运行（dry-run）导入。 | [PRD.md](../../docs/prd/PRD.md) §7/§8 | P2 定时不重复与排除验收 |
| `WP-P2-03` | **碎片纯复测模式与个人稳定期乘子校准建议**：支持 10 分钟快速复测入口及基于长期个人复测记录的乘子修订提示。 | [01-assessment-research.md](../../docs/prd/01-assessment-research.md), [PRD.md](../../docs/prd/PRD.md) §8 | 试用指标跟踪 |
