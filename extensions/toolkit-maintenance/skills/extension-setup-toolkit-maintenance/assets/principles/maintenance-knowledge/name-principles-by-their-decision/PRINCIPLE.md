---
description: 创建或调整原则目录名、scope 与 description 时使用。
---
# 以具体取舍命名原则并写明触发情境

原则遵循 `principles/<scope>/<principle>/PRINCIPLE.md` 两级布局。目录名表达判断内容，`description` 说明选读时机。

命名与头字段应遵循以下要求：
- `scope` 与二级目录名均应使用合法扁平 token；二级目录名采用表达具体判断或取舍的动宾或主谓短语（如 `expose-contracts-not-implementation-details`），不应使用泛化名词（如 `document-rules`、`general`）。
- YAML 头必填 `description`。场景敏感的原则可在 `judgementBranches` 中引用 core 判断文档的目录名与 `branchId`。问句和场景文字由对应的 `JUDGEMENT.md` 维护。
- `description` 写明触发该判断的具体工作动作与情境，与同 `scope` 下其他原则形成清晰区分，不堆砌无区分度套话。
