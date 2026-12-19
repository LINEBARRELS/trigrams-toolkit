---
name: principle-maintenance
description: 仅在用户显式调用时，从项目实践与设计讨论中提炼或修订可跨任务复用的项目原则，经用户审定后入库。
disable-model-invocation: true
metadata:
  harness-toolkit-type: workflow
---

# principle-maintenance

## 提炼与修订

结合项目事实与用户意图，判断哪些经验能跨任务复用。单次实现约定留在设计文档，历史取舍留在决策记录。

用 `handbook list --kind principle --scope <分类> [<分类> ...]` 查找相关原则，分类未知时先查 `handbook scopes --kind principle`。核对正文时复用已读内容，按需用 `handbook load <ID>` 补读。已有原则足以覆盖时，指出适用条目，无需起草。

- 每条原则只回答一个可独立判断的问题，写清适用条件、判断标准、必要理由、例外与来源。
- 新增时优先复用已有分类，避免重名。修订时沿用原身份，核对实际使用方、在途工作与重验需求。

## 草稿与审定

草稿保存至 `docs/research/principle-drafts/<scope>/<name>.md`。`scope` 与 `name` 使用小写英文单词，以连字符分隔。

- YAML 头必填 `description`。需要按场景检索时，核对已有 judgement 定义，在 `judgementBranches` 中填写对应的 `{judgement, branchId}`。
- 按正式入口 `docs/knowledge/principles/<scope>/<name>/PRINCIPLE.md` 核对相对引用和附件位置。

将草稿、目标身份与修订影响交用户审定。用户已明确批准正文和目标身份的条目可直接入库，其余保留为待审草稿。

## 入库

在目标项目根逐条导入已审定的草稿。`FILE` 为草稿路径，`SCOPE` 和 `NAME` 取自已审定的目标身份。

普通项目沿用 `project:principle:<scope>/<name>`。在 Trigrams toolkit 自身的源码仓库维护正式知识库时，用该仓库的可编辑安装，核对目标身份为 `core:principle:<scope>/<name>`。

```sh
handbook import-principle FILE --scope SCOPE --name NAME [--replace]
```

`--replace` 仅用于修订已有原则。变更身份前先明确迁移方式与旧入口的处理办法。写入失败时，根据 `error.current` 核对实际写入状态，再决定如何重试。

核对返回的 `resourceId` 与 `entryPath`。运行 `handbook validate`，确认 `checkedSources` 包含目标来源目录。交付入库结果、校验结论与待审草稿。
