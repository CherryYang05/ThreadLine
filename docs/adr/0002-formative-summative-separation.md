# ADR 0002：严格隔离日常形成性反馈（概念四层级与缺口）与总结性领域能力计分（V/F/U）

- **状态**：已采纳（2026-12-05）
- **关联规格**：[01-assessment-research.md](../prd/01-assessment-research.md)、[02-research-maturity-prd.md](../prd/02-research-maturity-prd.md)、[03-scoring-and-data-spec.md](../prd/03-scoring-and-data-spec.md)

## 背景

系统同时存在两类评估诉求：（1）日常跨会话学习需要高频探测已有认知、记录概念混淆、安排跨日微复测并控制学习深度；（2）领域能力追踪需要用 100 分制量表（`V` 已验证 / `F` 已测未达标 / `U` 未判定）衡量可审查的研究与工程能力。若将两者混同，会导致日常答对即虚增领域分，或日常口头答错即扣减正式已验证分（诱导用户隐藏无知）。

## 决策

1. **单概念掌握深度统一为行为四层级**：`unverified`（未验证）→ `recognition`（接触识别）→ `recall`（独立解释）→ `application`（独立应用）→ `transfer`（迁移验证）；`独立研究` 仅作为领域级多标准复合里程碑，不为单概念另设平行百分制。
2. **服务端强制 `assistance_level` 防迎合门控**：`scaffolded`（分步引导）与 `answer_revealed`（看答案复述）最高只能记为 `recognition`，不得升级独立掌握层级、不得关闭待跨日验证缺口、不得通过要求独立完成的基准标准。
3. **双强度时间门控**：同次会话内（`< 18h`）首次无提示达标只记 `provisional_same_day`（缺口为 `remediated_pending_delay_check`），须经跨日无提示验证或独立可核查工程产物验证才升为 `consolidated_delayed`（缺口 `resolved`）。
4. **计分防火墙**：日常认知探测与不等价口头微复测不直接加减 `V/F/U`；若微复测失误涉及已通过标准（`V`），仅附加 `建议复核` 标记，唯有同等目标、难度与帮助条件的正式复测经确认后才更新 `V/F/U`。

## 后果与约束

- 数据层共用同一套 `Evidence` 与 `Concept` 实体，禁止拆分两套互相脱节的证据表。
- 评分引擎单元测试必须显式覆盖 [03-scoring-and-data-spec.md](../prd/03-scoring-and-data-spec.md) 第 1–19 条验收断言及 [rsi-hccl-golden.fixture.json](../../specs/fixtures/rsi-hccl-golden.fixture.json)。
