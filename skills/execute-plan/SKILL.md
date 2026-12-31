---
name: execute-plan
description: 调度、完成一个 Plan 的开发流程循环，派发独立执行与审核 subagent，组织交付、整合与 Plan 状态维护；Use only when explicitly specified。
metadata:
  harness-toolkit-type: workflow
---

# execute-plan

## 模式分流

按目标 Plan `summary.md` 的 YAML 头 `plan-type` 分流：

- `agile`：执行[Agile 模式调度指引](references/agile/guide.md)。
- `flow` 或未声明（legacy 兼容）：执行[Flow 模式调度指引](references/flow/guide.md)。

## 通用规则

1. **职责隔离**：主 Agent 专职调度与状态维护，不阅读子代理约束文档，不修改业务产物或代为取证（断点恢复时可只读核对工作区）。
2. **开发与审核独立**：开发与审核应分派给独立 subagent，防止同上下文确认偏误；缺少独立 subagent 能力时暂停并报用户。
3. **传递约束路径**：派发 subagent 时传入对应约束文档的绝对路径。
4. **保留历史证据**：不修改非当前 Plan 或已完成 Plan 的记录与产物。
