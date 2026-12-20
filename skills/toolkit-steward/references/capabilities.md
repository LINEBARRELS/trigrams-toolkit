# 能力选用指南

## 按工作目标选择

根据目标选择所需能力。涉及分阶段交付、持续追踪或独立审核时，可用 Plan 组织工作。

| 工作目标 | 推荐入口 |
| --- | --- |
| 按已有设计依据实现或修复功能 | 直接实施并验证。需要开发方法时查阅 `core:workbook:programming-development` |
| 讨论架构、设计探索、划分模块职责或维护 Spec | `architect` |
| 为当前判断查找适用原则 | `principles` |
| 查阅已有工作方法 | 明确指定 `workbook`，加载资料后按用户要求决定是否执行 |
| 定制项目工作方法 | `core:workbook:meta` |
| 按提交区间整理 Git 关键变更 | `core:workbook:git-history` |
| 润色中文技术文档 | `doc-polish` |
| 诊断工具包环境或接入项目 | `toolkit-steward`，接入时加载 `core:workbook:project-setup` |
| 制定或修订工作计划 | 明确指定 `to-plan` |
| 执行已有 Plan 并组织独立审核 | `execute-plan` |

以下能力仅由用户显式调用。咨询时可推荐对应入口。

| 工作目标 | 手动调用 |
| --- | --- |
| 将编程原则转为编译器、Linter 或依赖检查规则 | `program-guard-setup` |
| 从源码审查耦合并生成可视化矩阵报告 | `axiomatic-audit` |
| 记录已确定的设计取舍及其演进 | `decision-maintenance` |
| 提炼或修订跨任务复用的项目原则 | `principle-maintenance`，草稿经用户审定后入库 |
| 汇总项目进度、待执行工作与下一步建议 | `progress-report` |

## CLI

在目标项目根执行项目命令。参数和输出格式见 `<命令> --help`。

| 命令 | 用途 |
| --- | --- |
| `handbook` | 查找、加载或校验资料，导入已审定的项目原则 |
| `project-state` | 登记或查询架构实体、成果及其关系 |
| `plan-toolkit` | 校验 Flow Plan 依赖，查询或更新 Task 状态 |
| `harness-install` | 预览和应用项目装配，归档指定的旧运行状态 |
