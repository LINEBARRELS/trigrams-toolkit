# Trigrams toolkit 开发与接入

Trigrams toolkit 采用统一 Python CLI 包、Vercel skills 与项目级扩展快照分发；整体职责与分层见[架构说明](../skills/toolkit-steward/references/architecture.md)。

## 准备开发环境

需要 Python 3.11+。在仓库根安装可编辑包和开发依赖：

```sh
python -m pip install -e '.[dev]'
```

安装后提供四个 CLI。`handbook` 和 `project-state` 用于日常资料查阅与架构登记。`plan-toolkit` 随 `flow` 模式的 Plan 工作流调用。`harness-install` 用于项目接入、扩展装配和旧状态归档。

源码与可编辑安装直接读取[正式知识库](knowledge/resources.json)。修改 core 原文后即可运行 `handbook load <ID>` 查看结果。提交前按[维护说明](maintenance.md#旧-cli-兼容材料)生成并校验旧 CLI 兼容材料。

四个命令从包元数据读取版本。CLI 版本、工具包版本和数据协议版本独立维护。运行依赖见 [`pyproject.toml`](../pyproject.toml)，发布版本见 [CLI 更新记录](cli-changelog.md)和[工具包更新记录](../CHANGELOG.md)。

四个 CLI 的帮助（`-h`／`--help`）和版本（`-v`／`--version`）可在任意目录查看。`handbook`、`project-state` 和 `plan-toolkit` 向上查找 `.agents/harness.json` 来确定项目根。`harness-install` 以当前目录为项目根。

## 验证、构建与发布

仓库根目录的 [tasks.py](../tasks.py) 封装了跨平台开发、构建、验收与发布入口（零额外依赖，`python tasks.py --help` 查看全部子命令）：

```sh
python tasks.py setup-hooks            # 启用本地 .githooks/ 分支与标签保护钩子
python tasks.py sync-core-skills       # 修改正式知识库后，生成旧 CLI 兼容材料
python tasks.py check                  # 资源校验、协议校验与 mypy
python tasks.py bump X.Y.Z                 # 更新工具包与资源清单版本（测试版可用 X.Y.Z-beta.1）
python tasks.py bump X.Y.Z --target cli    # 更新 pyproject.toml 中的 CLI 版本
python tasks.py check-release --tag vX.Y.Z       # 核对工具包版本、标签和更新记录（正式版可加 --stable-only）
python tasks.py check-release --tag vcli-X.Y.Z   # 核对 CLI 版本、标签和更新记录
python tasks.py test                   # 运行 tests/ 与 tests/runtime/ 全部测试
python tasks.py build                  # 清理并构建标准 sdist 与 wheel 至 dist/
python tasks.py verify-package         # 使用 uv 在仓库外隔离验收 dist/ 发行包
python tasks.py publish --test         # 可选：本地试发 TestPyPI 或应急手动上传（支持 --dry-run）
```

按改动范围也可单独运行 `tests/` 或 `tests/runtime/` 中的测试（例如 `test_project_state.py`、`test_project_paths.py`）。`build` 默认先生成 sdist 再由 sdist 构建 wheel 输出到 `dist/`，并同步在 `.tmp/direct-wheel/` 生成直接 wheel 供一致性校验；隔离验收回执保留在 `.tmp/package-check/`。命令手册与协议位于 `src/trigrams_toolkit/resources/<component>/`。

CI 在 Ubuntu 与 Windows 的 Python 3.11／3.13 上运行源码检查与测试。改动涉及 CLI 包或其构建和验收流程的发版 PR 还会运行构建与隔离安装验收。将 `vcli-X.Y.Z` 标签推送到远端后，GitHub Actions 验收并发布 CLI 包到 PyPI。具体配置见[维护说明](maintenance.md)。

## 目标安装与项目接入

### 安装 CLI 与核心 Skill

只查阅 core 资料时，安装 CLI 即可。无需安装 Skill 或接入项目。

```sh
uv tool install -U trigrams-toolkit
handbook load core:workbook:project-setup
```

使用 Agent 工作流时，准备好能运行 `npx` 的 Node.js。按使用范围选一条命令。项目安装在目标项目根执行。

| 核心 Skill 范围 | 安装命令 |
| --- | --- |
| 仅当前项目 | `npx skills add LINEBARRELS/trigrams-toolkit/skills --skill '*'` |
| 全局 | `npx skills add LINEBARRELS/trigrams-toolkit/skills --skill '*' -g` |

Vercel skills 默认读取 `main`。选择测试版或开发分支时，在来源路径末尾附加 `#<tag>` 或 `#dev`，例如 `LINEBARRELS/trigrams-toolkit/skills#v0.9.0-beta.1`。使用 Claude Code 时附加 `-a claude-code`。宿主目录与排查步骤见[安装与恢复指引](../skills/toolkit-steward/references/deployment.md)。

### 接入项目与启用扩展

请 `toolkit-steward` 加载 [`core:workbook:project-setup`](knowledge/workbooks/project-setup/WORKBOOK.md)，说明目标宿主和依赖 Skill 的安装范围。按需核对配置、完善入口和文档。维护 `AGENTS.md` 时保留「项目术语」及其查阅和更新规则。仅在用户明确要求时整理存量资料。

**仅在项目内安装依赖时，每次装配预览都要传入 `"skillScope": "project"`。** `npx skills add` 的安装位置不会改变装配默认值。省略该字段或传入 `"global"` 时，应用会在全局目录检查并补齐 `answer-me-with-html` 和 `smell-check`。

1. 如果要启用扩展，在项目根运行 `npx skills add LINEBARRELS/trigrams-toolkit/extensions/<extension>/skills --skill '*'`，把 `<extension>` 替换为扩展名。分支、标签与宿主选项同上。
2. 在项目根运行 `harness-install install preview --input <输入文件>`。预览只读，可离线执行。输入示例 `{"skillScope":"project"}` 沿用现有宿主与扩展，首次默认使用 Codex。新增扩展时，`extensions` 应列出要保留的完整集合。传入 `[]` 会停用全部扩展。
3. 核对预览响应的 `data.parameters`、变更和冲突。确认后，将完整的 `data` 对象作为 `preview`，连同 `confirmedBy` 按[装配协议](../src/trigrams_toolkit/resources/installation/PROTOCOL.md#预览应用与回执)应用。项目范围只检查并补齐项目内依赖。
4. 如已启用扩展，按项目内 `extension-setup-<extension>/SKILL.md` 补充配置和文档。
5. 运行 `handbook validate` 核对实际来源。若更改了登记状态或已登记成果路径，再运行 `project-state validate`。

### 存量项目升级与回退

已有项目可继续使用原命令和资料 ID。升级或回退组件无需重新接入、同步扩展或改写项目资料。项目继续读取原有扩展快照，直到显式预览并应用同步。

| 组合 | 读取与使用方式 |
| --- | --- |
| 先升级 CLI 或两者均升级 | 发行包内置 core。原有全局 Skill 可以保留，回退 Skill 也不改变包内资料 |
| 先升级 Skill，仍用旧 CLI | 保留目标宿主全局安装的 `principles` 和 `workbook`。旧 CLI 读取其中的兼容材料，继续用 `handbook load`。装配沿用原全局范围，省略 `skillScope` |
| 回退到旧 CLI | 先确认上述全局 Skill 及附件可用。只安装项目 Skill 的环境应先恢复全局 Skill，或继续使用自带 core 的 CLI |

需要定位附件时，支持该命令的 CLI 可用 `handbook locate core:workbook:project-setup` 获取 `entryPath`。以入口文件所在目录为基准打开 `references/core-config.md` 或 `assets/templates/.gitignore`。旧 CLI 沿用全局 `workbook` Skill 内的 `workbooks/project-setup/`。

工具契约与命令细节见[装配协议](../src/trigrams_toolkit/resources/installation/PROTOCOL.md)及 [Project State 协议](../src/trigrams_toolkit/resources/state/PROTOCOL.md)。
