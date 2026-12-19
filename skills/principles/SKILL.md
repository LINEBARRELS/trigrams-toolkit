---
name: principles
description: 根据当前工作查询、加载 principle（特定领域泛用的决策准则与质量规范），用于指导方案设计、工作执行中的取舍判断。
metadata:
  harness-toolkit-type: content-loading
---

# principles

已知原则 ID 时直接读取正文。需要筛选时，按任务涉及的分类运行 `handbook list --kind principle --scope <分类> [<分类> ...]`。分类未知时先查 `handbook scopes --kind principle`。仅在需要盘点全部原则时省略 `--scope`。

- 常规候选按 `resources[].description` 判断。
- 条件候选按 `judgements[].question` 判断。分支的 `when[]` 任一条件满足时，按描述选取该分支中的适用原则，含跨分类候选。

按完整 `resourceId` 复用当前上下文中仍适用的正文。只对缺少正文的所选 ID 运行 `handbook load <ID> [<ID> ...]`。
`list` 返回的内容仅为**候选清单**，不等同于全部适用；只有通过 `load` 读取正文的 principle，才可作为工作指导与参考。
原则仅作为工作中的重要参考，切勿进行无视具体工作场景和工作内容的刻板模仿，持续评估当前已读的原则内容是否仍然适用。