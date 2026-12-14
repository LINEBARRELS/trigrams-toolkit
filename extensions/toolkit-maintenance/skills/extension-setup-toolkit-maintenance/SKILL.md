---
name: extension-setup-toolkit-maintenance
description: 声明 toolkit-maintenance 扩展的接入约定与维护路径增量。
disable-model-invocation: true
metadata:
  harness-toolkit-type: workflow
---

# 接入工具包维护扩展

本 Skill 携带 toolkit-maintenance 的[扩展清单](assets/extension.json)、principles 与 workbooks，资源身份沿用 `toolkit-maintenance:*`。使用 `core:workbook:project-setup` 管理扩展时，按项目路径查阅本说明。

## 1. 资源结构与依赖检查

- 确认项目根已由 `harness-install` 装配 `.agents/extensions/toolkit-maintenance/` 快照。
- 本扩展无额外必需领域 Skill，不改变核心成果类型，也不部署项目工具。
- 运行 `handbook validate` 确认扩展快照通过校验；扩展开发与结构合规核验加载 `toolkit-maintenance:workbook:maintenance-extension`，日常维护按材料类型从 `maintenance`、`maintenance-extension`、`maintenance-knowledge`、`maintenance-workbook`、`maintenance-skill`、`maintenance-tooling` 六个 scope 按需加载原则。

## 2. 特定目录路径

沿用项目已有目录。启用本扩展无需预建目录或文件。

## 3. 项目级文档补充与新增

- **补充现有核心文档**：若项目存在专门的工具包维护源码目录、审核文稿或校验命令，沿用 `AGENTS.md` 的组织方式补充实际路径、用途与命令。新增项目级术语时，在「项目术语」正文中维护定义或查阅位置。
- **按需新增扩展专属文档**：无。
- **移除扩展清理项**：移除本扩展时，仅清理 `AGENTS.md` 中已失效的扩展专属导航、命令与术语引用。保留「项目术语」及其维护规则、项目自有定义、文稿与源码。

## 4. 存量迁移与归档建议（按需）

无领域专属迁移或归档项。
