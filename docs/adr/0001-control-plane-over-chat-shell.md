# ADR 0001：采用“MCP 状态控制面 + 极简开放学习者模型工作台”，不自建封闭聊天壳

- **状态**：已采纳（2026-12-05）
- **关联规格**：[PRD.md](../prd/PRD.md) §1/§3/§5/§6

## 背景

ThreadLine 的核心场景是跨会话自适应技术学习与研发推进（如 AI Infra、分布式训练仿真、HCCL 通信剖析）。学习天然发生在异构环境中：网页/移动端 ChatGPT 读论文与推演概念、代码终端（Codex / Claude Code / Cursor）阅读源码与分析 profiler trace、Notion 沉淀长文。

编码或设计 Agent 在看到“AI 自适应学习系统”时，常默认搭建一套自带对话框的独立 Tutor Chat Web 应用。

## 决策

1. **ThreadLine 不实现独立对话聊天界面，也不在后端硬编码教学对话流**。具体出题、讲解、苏格拉底追问与代码批改由用户日常使用的外部 AI 会话完成。
2. **ThreadLine 聚焦于“1 个确定性状态决策内核 + 2 个交互切面”**：
   - **内核（Backend Control Plane）**：维护单一权威记录（计划、活动、概念关系、结构化知识缺口、证据、正式能力判定、版本与来源排除），并确定性计算《动态接续简报》、复测时间预算与辅助等级限高。
   - **会话切面（MCP + Portable Skill）**：通过 [threadline-mcp-tools.json](../../specs/mcp/threadline-mcp-tools.json) 与 [threadline-tutor SKILL.md](../../skills/threadline-tutor/SKILL.md) 赋能任意外部 AI 会话。
   - **治理切面（Minimalist Web Workbench）**：严格维持 `今日`、`计划`、`学习档案`、`知识`、`周报`（及 P1 `领域`）页面层级，不新增“错题本页”或“闪卡打卡页”，不引入手工日常维护表单。

## 后果与约束

- 任何前端实现任务不得新增聊天窗口组件或破坏现有五页克制布局。
- 任何状态流转（掌握层级限高、当堂与跨日巩固跃迁、`V/F/U` 分数计算、并发版本锁）必须在服务端确定性执行，严禁信任外部 LLM 自发提交的摘要结论或口头打分。
