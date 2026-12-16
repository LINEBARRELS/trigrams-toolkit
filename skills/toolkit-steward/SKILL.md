---
name: toolkit-steward
description: 未知当前项目整体结构、工作方式与工具约定，或需要安装、了解、排查 Trigrams toolkit 时使用。可直接通过项目文档了解工作内容与方式时不必使用该 skill。
metadata:
  harness-toolkit-type: workflow
---

# toolkit-steward

## 接手项目

检查项目根是否存在 `.agents/harness.json`。

- 没有装配记录时，沿用项目现有做法。可通过 `principles` 或直接用 `handbook` 查阅核心原则，无需先接入项目。
- 有装配记录时，优先按项目 `AGENTS.md` 的指引开展工作。仅在问题涉及具体配置时核对记录内容。

若只是接手工作，了解约定后就继续原任务，不再加载本 Skill 的参考资料，也不主动介绍工具包或建议安装。

## 咨询与诊断

无论项目是否接入，已有可靠依据时直接回答，必要时按问题选读资料。

| 问题 | 参考资料 |
| --- | --- |
| 这项工作可以直接做吗？该选哪个 Skill、workbook 或 CLI？ | [能力选用指南](references/capabilities.md) |
| 各组件如何协作？项目知识放在哪里？ | [体系架构](references/architecture.md) |
| 怎样核实实现、进度、登记关系或安装状态？ | [查阅依据](references/contracts.md) |
| 如何安装工具或恢复缺失的依赖？ | [安装与恢复](references/deployment.md) |

咨询与诊断保持只读。区分已核实的事实与未知项，不自行补写或同步缺失、过期的记录。

## 项目接入与维护

用户明确要求接入或调整项目配置时，通过 `workbook` 加载 `core:workbook:project-setup`，按请求范围执行。扩展管理与存量迁移也只在用户明确要求时开展。

项目级安装时，按[安装范围](references/deployment.md#装配时的依赖范围)执行工作方法中的依赖补齐步骤。每次接入、增补或同步都在预览输入中传入 `"skillScope":"project"`。工作方法中的全局依赖说明适用于原全局用法。旧 CLI 沿用原参数，无法满足仅在项目内安装的要求时，先说明缺少的能力，避免写入全局目录。
