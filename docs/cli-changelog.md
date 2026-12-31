# CLI 更新记录

四个 CLI 共用 `trigrams-toolkit` Python 包。版本号以 `pyproject.toml` 为准。

## 0.9.4

- `project-state find` 可重复传入 `--id`，一次核对多个登记 ID。结果自动去重，指定模块、类型等条件时只返回同时满足这些条件的记录。
- `find` 每页默认返回 20 条，上限提高到 50 条。需要沿用原来每页 5 条的脚本可显式传入 `--limit 5`。本次升级无需迁移登记数据。

## 0.9.3

- 新增 `project-state summary`，只返回模块、功能、成果和额外关系的登记数量。
- 新增 `project-state find`，可按名称、ID、文稿路径、类型或归属组合查询。默认返回 5 条，单页最多 20 条。用 `project-state find --path docs/ARD.md` 可核对文稿声明的身份是否已登记，无需扫描文稿目录。
- [项目接入模板](knowledge/workbooks/project-setup/assets/templates/.rgignore)在 ripgrep 全仓检索时跳过根目录的 `.project-state/state.json`。已有项目可将 `/.project-state/state.json` 加入 `.rgignore`。本次升级无需迁移登记数据。

## 0.9.2

- 更新随包交付的[项目接入资料](knowledge/workbooks/project-setup/WORKBOOK.md)与 [Git 关键变更整理流程](knowledge/workbooks/git-history/WORKBOOK.md)。编写项目文档、迁移清单和变更记录时，无需预先加载 `doc-polish`。

## 0.9.1

从 CLI 0.7.0 升级时，可保留原有全局 Skill。已有项目继续使用原来的资料 ID、扩展快照和在途 Plan。[升级与回退](getting-started.md#存量项目升级与回退)

- CLI 包自带 core 资料和附件，`handbook` 无需安装 Skill 即可读取。可用 `handbook locate <ID>` 定位原文，原有 `load` 用法不变。[资料来源与安装](../src/trigrams_toolkit/resources/handbook/PROTOCOL.md#资源清单与安装)
- `harness-install install preview` 新增可选的 `skillScope`。每次预览传入 `project` 时，应用仅在项目内补齐依赖。省略时沿用全局范围。[装配协议](../src/trigrams_toolkit/resources/installation/PROTOCOL.md#项目根与资源来源)

## 0.7.0

- `handbook` 新增 `judgement` 资源类型。`list --kind principle` 在 `resources` 中返回常规候选，并在 `judgements` 中按场景列出条件候选。原则作者可通过 `judgementBranches` 引用分支。旧原则头中的 `decision`、`question` 和 `suitable` 应迁移到 judgement 定义和分支引用。[Handbook 协议](../src/trigrams_toolkit/resources/handbook/PROTOCOL.md)
- `handbook load` 统一返回 `resources`，每项仅含 `resourceId` 和 `content`。调用方应从完整 ID 识别资源，并从 Markdown 全文读取头信息。Workbook 的显式依赖仍先于引用者返回。[批量加载](../src/trigrams_toolkit/resources/handbook/PROTOCOL.md#批量加载与错误)
- 四个 CLI 的 JSON 响应移除顶层 `ok` 字段。脚本应使用进程退出码判断成功或失败，并从 `error` 读取错误详情。[CLI 使用说明](../src/trigrams_toolkit/resources/shared/GLOBAL-TOOLS.md)
- `handbook import-principle` 在写入前校验原则引用的 judgement 分支，并验证草稿能以预期 ID 入库。[原则入库](../src/trigrams_toolkit/resources/handbook/PROTOCOL.md#原则入库)

## 0.6.0

- `harness-install install preview` 移除 `platforms` 输入，扩展清单的 `install` 条目也移除 `platforms`。升级时从输入及自有扩展清单删除该字段。目标宿主通过 `agent` 指定。
- CLI 包移除 Codex、Claude 和 Pi Web 宿主适配器。安装器仍可读取含 `platforms` 的版本 2 `.agents/harness.json`。重新预览并应用装配会清理旧受管适配器。存在本地修改时，预览会报告冲突并保留文件。[安装协议](../src/trigrams_toolkit/resources/installation/PROTOCOL.md)

## 0.5.3

- 这是独立发版前最后一个共用版本。后续 CLI 版本从这里递增。此前的 CLI 变更见[工具包更新记录](../CHANGELOG.md)。
