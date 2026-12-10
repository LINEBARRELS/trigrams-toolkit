---
name: to-plan
description: 基于当前工作目标和相关文档，选择 workbook、principle，创建或修订 Plan（工作计划）并完成规划检查；Use only when explicitly specified。
metadata:
  harness-toolkit-type: workflow
---

# to-plan

## 模式分流

选择一种模式并读取对应总文档：

- **Agile 模式（默认）**：适用于日常及绝大多数多步研发工作。读取并执行[Agile 模式规划指引](references/agile/guide.md)。
- **Flow 模式（按需）**：仅用户显式指定时使用，适用于跨会话强状态追踪、复杂多 Task 拓扑校验，或需要强流程约束兜底的场景。读取并执行[Flow 模式规划指引](references/flow/guide.md)。

## 跨模式共性规则

1. **方法与原则准备**：规划前使用 `workbook` skill 选择适配的工作方法，并使用 `principles` skill 加载所选 `workbook` 在 `includes` 中声明的原则。正式依据缺少关键公共契约时，明确缺项，继续不依赖缺项的规划。
2. **文稿精炼与依据定位**：动笔编辑文档前加载 `doc-polish` skill。已有正式依据通过路径与章节锚点定位，不在 Plan 中复抄既有决策、设计正文或通用运行规则。
3. **以正式设计为依据**：Plan 仅以正式设计文档为准；`docs/research/` 属于未定型的探索草稿，不在 Plan 中参考或引用。
4. **保留历史审计证据**：已完成的 Plan 与交付记录属于审计证据，现行代码演进与引用重构不逆向修改历史 Plan 正文与任务数据。
5. **保证 Plan 独立可读**：编写 Plan 时假定执行者与审核者未参与当前对话，不写入仅在当前对话成立的临时编号、清单序号或非正式概念。
