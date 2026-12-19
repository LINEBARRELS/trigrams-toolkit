# 安装与恢复指引

## 安装 CLI 与 Skill

运行 `uv tool install -U trigrams-toolkit` 从 PyPI 安装或升级 `project-state`、`plan-toolkit`、`handbook` 和 `harness-install`。CLI 包自带 core 资料、Schema 与核心类型。查阅资料时按[资料类型查找候选](contracts.md)，已知 ID 可直接用 `handbook load <ID>`。

按用户选择的范围安装核心 Skill。项目安装命令在目标项目根运行。

| 目标 | 命令 |
| --- | --- |
| 当前项目 | `npx skills add LINEBARRELS/trigrams-toolkit/skills --skill '*'` |
| 全局 | `npx skills add LINEBARRELS/trigrams-toolkit/skills --skill '*' -g` |

Vercel skills 默认读取 [Trigrams toolkit](https://github.com/LINEBARRELS/trigrams-toolkit) 的 `main` 分支。选择测试版或开发版时，在来源路径末尾附加 `#<预发布标签>` 或 `#dev`。Claude Code 可附加 `-a claude-code`。扩展 Skill 只装在项目内。

在工具包源码仓库开发时，运行 `python -m pip install -e '.[dev]'` 安装可编辑入口。`handbook` 直接读取正式知识库。`--agent` 选择宿主，省略时沿用 `.agents/harness.json` 的记录或默认 `codex`，不改变 core 来源。

## 装配时的依赖范围

在项目根运行 `harness-install install preview --input <输入文件>`。预览只读，可离线运行。首次装配、增补或同步时，`install apply` 可能联网补齐 `answer-me-with-html` 和 `smell-check`。

- **项目安装**每次在预览输入中传入 `"skillScope":"project"`。例如 `{"skillScope":"project"}` 沿用已有宿主和扩展。首次启用 game 扩展时可用 `{"agent":"codex","extensions":["game"],"skillScope":"project"}`。增补时列出要保留的完整扩展集合。应用只检查并补齐项目内依赖，不写全局 Skill 目录。
- **全局安装**省略 `skillScope` 或传入 `"global"`。这是 `project-setup` 中全局依赖说明的适用范围。

核对预览响应的 `data.parameters`。将完整的 `data` 对象作为 `preview`，连同 `confirmedBy` 交给 `install apply`。范围只对本次装配生效，不写入项目记录。安装核心 Skill 的命令不会替装配预览选择范围。

## 升级与回退

升级 CLI 后，原有命令、资料 ID 与项目快照可继续使用，无需重装 Skill 或重新装配。若先升级 Skill 或回退到旧 CLI，保留目标宿主全局的 `principles` 和 `workbook` 及其附件。旧 CLI 沿用 `handbook load`，不要求 `locate`，预览时省略 `skillScope`。若用户要求仅写项目目录，先核对 `harness-install install preview --help` 支持 `skillScope`，不能用旧版全局装配代替。

## 诊断与恢复

1. **CLI 命令缺失或版本异常**。确认已完成 `uv tool install`（或开发态可编辑安装）并将工具目录加入 `PATH`。可在任意目录运行 `<工具> -v` 核对四个命令的版本，或运行 `<工具> -h` 查看用法。
2. **core 资料缺失**时，用 `handbook validate` 核对 `checkedSources`。发行包核对 CLI 安装，源码与可编辑安装核对 `toolkit.json` 指向的清单和资源根。旧 CLI 核对全局 Skill 目录。
3. **Skill 缺失或不同步**时，按目标宿主和安装范围核对目录。Codex 与 Pi 使用 `.agents/skills/`，Claude Code 使用 `.claude/skills/`。项目安装从项目根查找，全局安装从用户主目录查找。若指定了 `CLAUDE_CONFIG_DIR`，Claude Code 的全局目录为 `$CLAUDE_CONFIG_DIR/skills/`。解决同名异源冲突后，按原范围重新安装。
4. **依赖补齐失败**时，按 `harness-install install apply` 报告的 Skill、范围和目标 `agent` 排查环境。确认本机 Node.js 与 `npx` 能运行当前 Vercel skills，并核对上游来源可达。修复后重试 `apply`，已装成功的 Skill 会被复用。
