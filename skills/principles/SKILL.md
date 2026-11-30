---
name: principles
description: 根据当前工作查询、加载 principle（特定领域泛用的决策准则与质量规范），用于指导方案设计、工作执行中的取舍判断。
metadata:
  harness-toolkit-type: content-loading
---

# principles

已知所需的适用 principle ID 时，运行 `handbook load [<ID> ...]` 读取正文（已读的原则不必重复加载读取）。

未知可用 scope 时运行 `handbook scopes --kind principle` 查看所有分类。
运行 `handbook list --kind principle [--scope <分类> ...]` 获取候选原则清单，并按结构挑选适用 principle：
- **`resources`（常规候选）**：按 `description` 判断是否契合当前工作。
- **`judgements`（条件候选）**：基于当前工作方向与工作内容特征思考 `question`，各分支的 `when[]` 的使用逻辑为 OR logic；综合判断当前工作匹配哪些分支，依据分支内候选 principle 的 `description` 挑选适用原则。

`list` 返回的内容仅为**候选清单**，不等同于全部适用；只有通过 `load` 读取正文的 principle，才可作为工作指导与参考。
原则仅作为工作中的重要参考，切勿进行无视具体工作场景和工作内容的刻板模仿，持续评估当前已读的原则内容是否仍然适用。