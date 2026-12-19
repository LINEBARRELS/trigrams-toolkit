# 项目事实与查阅依据

按问题选择依据。设计、登记信息和实际行为有出入时，分别说明差异及其证据。

| 要确认的事实 | 查阅位置 |
| --- | --- |
| 实际行为与交付结果 | 当前源码、配置、运行结果和验证证据。审核结论查对应交付记录 |
| 产品范围与技术约定 | 项目入口指向的 PRODUCT、DEVTECH、ARD 与对应的正式 Spec |
| 设计取舍与关键变更 | 决策记录、复盘、Git 历史和当时的交付证据 |
| 架构身份与关系 | 用 `project-state` 查询登记关系，对照文稿头与实际路径 |
| 可用原则和工作方法 | 原则用 `handbook list --kind principle --scope <分类>`，工作方法用 `handbook list --kind workbook`。已知 ID 可直接用 `handbook load` 读正文，用 `handbook validate` 核对来源 |
| 安装与资源归属 | `.agents/harness.json` 记录宿主、扩展与文件基线。核对项目快照及 `docs/resources.json` 中的自建资料声明。Vercel skills 管理 Skill 目录与 `skills-lock.json` |
| 迁移与归档 | 迁移建议查 `migration/checklist.md`，退役文档查项目归档目录，旧运行状态查 `.harness-archive/<批次>/` |

## Plan 与归档检索

全仓搜索可能跳过 Plan 和归档资料。直接读取已知路径，或从项目约定的目录开始检索，默认分别为 `docs/plans/` 和 `docs/archives/`。例如用 `rg --files -g 'summary.md' docs/plans` 查找计划。

按 `summary.md` 头部的 `plan-type` 核对进度。

- `agile` 读取 `status` 与 Stub 复选框，再对照实际成果和交付记录。整份 Plan 的终验结论见根级 `review.md`。
- `flow` 及未声明模式的历史 Plan 用只读的 `plan-toolkit inspect` 查询。任务要求见 `tasks/Txx/task.md`。状态快照 `plan.json` 缺失或过期时说明未核实的范围。
