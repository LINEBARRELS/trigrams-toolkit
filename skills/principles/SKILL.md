---
name: principles
description: 根据当前工作查询、加载 principle（特定领域泛用的决策准则与质量规范），用于指导方案设计、工作执行中的取舍判断。
metadata:
  harness-toolkit-type: content-loading
---

# principles

`list` 返回的内容仅为**候选清单**，不直接生效；只有通过 `load` 读取正文的 principle，才可作为后续工作的指导与参考。

## 获取 principle 清单

未知可用 scope 时可运行 `handbook scopes --kind principle` 查看所有 scope。
未知目标 ID 时，运行 `handbook list --kind principle --scope <分类> [<分类> ...]` 获取候选清单，并按结构筛选目标 principle ID：
- **`resources`（常规候选）**：按 `description` 判断是否契合当前工作。
- **`decisions`（分支候选）**：需先做路线抉择的候选组。基于当前工作方向与工作内容特征思考 `question`，决定最匹配的 `when` 分支（分支间互斥），再从命中分支的 `resources` 中按 `description` 挑选 principle；当工作内容变更、已挑选 principle 不再适用时，可重新思考该进入的 `when` 分支，并重新挑选适用 principle。

## 确定读取 principle

已知或选定 principle ID 后，运行 `handbook load <ID> [<ID> ...]` 加载并读取正文（已读的原则不必重复加载），已加载的 principle 作为后续工作的指导。
