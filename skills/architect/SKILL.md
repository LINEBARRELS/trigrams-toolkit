---
name: architect
description: 进行技术设计探索，或维护 DEVTECH、ARD 与 Implementation Spec。用于宏观架构、Module / Feature 边界与正式 Spec 契约变更。
metadata:
  harness-toolkit-type: workflow
---

# architect

## 模式分流

按涉及的任务类型阅读尚未读过的规范（已读规范直接沿用，不预读无关规范）：

| 任务类型 | 默认路径 | 规范 |
| --- | --- | --- |
| 非正式探索（调研 / 选型 / 方案研讨） | `docs/research/<topic>/` | [非正式设计探索](references/design-exploration.md) |
| 正式技术总览（技术栈 / 架构层 / 核心机制） | `DEVTECH.md` | [DEVTECH](references/devtech.md) |
| 正式架构规划（Module → Feature） | `docs/ARD.md` | [ARD](references/ard.md) |
| 正式模块契约、Spec 摘要化（Spec / 源码索引） | `docs/implementation-specs/` | [Implementation Spec](references/implementation-spec.md) |

## 注意事项

- **原则按需增量**：开始前根据当前工作内容使用 `principles` skill 按需增量读取适用原则，各规范中标注了该任务类型强相关的 principle scope。
- **探索与正式分离**：探索结论留在 `docs/research/`，不自动正式化、不登记身份；正式文档编写与项目开发时可参阅 `deep-dive` 结论作为参考输入，但不允许链接研究草稿。