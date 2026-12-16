# S05 文档与调用方交接

## 现行入口

- README、AGENTS、CONTRIBUTING 与[开发与接入](../../../getting-started.md)指向正式知识库，说明 CLI 独立使用、两种安装范围与升级回退。同步了 PyPI 说明、第三方声明、公共 CLI 说明和两份更新记录的未发布章节。
- [维护与发布](../../../maintenance.md#维护-core-资料)记录原则调研、用户审定和入库，workbook 候选稿演练与定稿目录，以及兼容材料的显式生成、只读核对与发布范围。
- [安装指引](../../../../skills/toolkit-steward/references/deployment.md)与 `workbook` 明确每次项目级预览传入 `"skillScope":"project"`。旧 CLI 仍用全局 Skill 和 `load`，不要求 `locate`。`principle-maintenance` 区分项目与核心原则入库。`axiomatic-audit` 可调用项目内或全局的报告 Skill。

## 自验

Windows、Python 3.13.4，使用 `.tmp/venv-313/Scripts/` 下的可编辑安装。

| 检查 | 结果 |
| --- | --- |
| `python tasks.py check` | 16 个 Skill、113 份资源、440 个本地链接、静态协议与 mypy 通过。 |
| `git diff --check` 与定向文档核对 | 17 个文件中的 106 个现行本地链接通过，含 24 个锚点。4 个 Skill 的 YAML 头及两份更新记录的历史章节与 HEAD 一致。 |
| `handbook validate`、`list --kind workbook`、`load`、`locate` | 源码仓库发现 55 个 core ID。隔离用户目录的空项目可查到 4 份核心 workbook。README 的 4 个示例和 `project-setup` 均与正式原文一致。命令退出后，从 `entryPath` 打开 4 份参考说明与 3 个隐藏模板。 |
| `harness-install install preview --input -` | 在临时项目实跑接入与安装指引中的 3 个 JSON 示例，包括首次启用 game。`data.parameters` 均保留项目范围，省略范围时沿用原结构。预览未新增项目或用户目录文件。 |

本轮未执行线上安装、构建或发布。安装范围实测见 [S04](../S04/result.md)，发行包和旧版本组合由后续集成验收覆盖。
