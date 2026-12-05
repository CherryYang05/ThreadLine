---
name: spec-and-contract-check
description: Development workflow skill for coding agents working inside the ThreadLine repository. Use whenever editing PRD documents, modifying JSON schemas or MCP contracts, updating golden fixtures, or implementing P0/P1/P2 backend and web modules.
---
# ThreadLine 规格、契约与实现同步核查规程

当你在本仓库修改需求文档、数据契约或编写应用代码时，按以下顺序执行，确保文档、Schema、黄金样例与代码实现完全一致。

## 1. 按任务最小集加载上下文（Progressive Disclosure）

不要一次性通读所有文件，按任务类型精准读取：

- **计划、活动、学习档案与基础动态接续（P0）**：
  1. [PRD.md](../../../docs/prd/PRD.md)
  2. [domain-entities.schema.json](../../../specs/schemas/domain-entities.schema.json) 与 [threadline-mcp-tools.json](../../../specs/mcp/threadline-mcp-tools.json)
  3. [p0-p2-work-packages.md](../../../specs/tasks/p0-p2-work-packages.md) 中对应的 `WP-P0-*`
- **概念四层级、延迟验证调度、知识缺口状态机与 100 分领域基准（P0/P1）**：
  额外按序读取 [02-research-maturity-prd.md](../../../docs/prd/02-research-maturity-prd.md) → [03-scoring-and-data-spec.md](../../../docs/prd/03-scoring-and-data-spec.md) → [04-rsi-benchmark-fixture.md](../../../docs/prd/04-rsi-benchmark-fixture.md) 及 [rsi-hccl-golden.fixture.json](../../../specs/fixtures/rsi-hccl-golden.fixture.json)。
- **架构边界存疑时**：查阅 [ADR 0001](../../../docs/adr/0001-control-plane-over-chat-shell.md) 与 [ADR 0002](../../../docs/adr/0002-formative-summative-separation.md)。

## 2. 不可违背的六条领域不变量（Invariants）

1. **单一权威源**：学习档案、知识页、领域页与 MCP 接续查询必须从同一套底层实体（`Activity / Evidence / LearningGap / JudgmentEvent / SelfStatement`）按当前有效版本推导，禁止维护第二套可独立涂改的分数或摘要表。
2. **辅助等级硬门控**：`assistance_level` 为 `scaffolded` 或 `answer_revealed` 时，服务端必须将 `demonstrated_depth` 截断为最高 `recognition`，禁止升级 `recall/application/transfer` 或将缺口置为 `resolved`。
3. **双强度时间门控**：同次会话内（`< 18h`）无提示通过只能置 `provisional_same_day` 与 `remediated_pending_delay_check`；必须经过跨日（`>= 18h`）无提示复测或独立可核查工程产物验证才升为 `consolidated_delayed` 与 `resolved`。
4. **计分防火墙**：`V + F + U == 100`（整数权重）。勾选任务、编辑自评、确认档案表述、日常不等价口头微复测均不得增减 `V` 或 `F`；日常微复测失误涉及已通过标准时仅置 `needs_reverification = true`（`建议复核`）。
5. **保主线与预算硬帽**：动态接续绝不静默增删或改期用户已确认的 `Plan` 任务；非阻塞缺口进入 `parked` 并带 `reopen_trigger`；单次复测槽默认 `<= 20%` 会话时长且 `<= 15 分钟`。
6. **版本锁与防回流**：写操作校验 `based_on_archive_revision` / 对象 `version` 与 `idempotency_key`；已被用户更正、撤回、停用或永久删除的结论写入 `SourceExclusion`，旧来源重导入不得恢复。

## 3. 提交前强制验证步骤（Definition of Done）

每次完成文档修订、契约更新或代码编写后，必须运行：

```bash
python3 scripts/verify_repo.py
```

若仓库已初始化应用测试套件（如 `pnpm test` / `pytest`），还须确保 [rsi-hccl-golden.fixture.json](../../../specs/fixtures/rsi-hccl-golden.fixture.json) 中的全部端到端断言通过后再提交。
