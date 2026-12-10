# Trigrams toolkit 开发与接入

Trigrams toolkit 采用统一 Python CLI 包、Vercel skills 与项目级扩展快照分发；整体职责与分层见[架构说明](../skills/toolkit-steward/references/architecture.md)。

## 准备开发环境

需要 Python 3.11+。在仓库根安装可编辑包和开发依赖：

```sh
python -m pip install -e '.[dev]'
```

安装后提供四个 CLI。`handbook` 和 `project-state` 用于日常资料查阅与架构登记。`plan-toolkit` 随 `flow` 模式的 Plan 工作流调用。`harness-install` 用于项目接入、扩展装配和旧状态归档。

四个命令从包元数据读取版本。CLI 版本、工具包版本和数据协议版本独立维护。运行依赖见 [`pyproject.toml`](../pyproject.toml)，发布版本见 [CLI 更新记录](cli-changelog.md)和[工具包更新记录](../CHANGELOG.md)。

四个 CLI 的帮助（`-h`／`--help`）和版本（`-v`／`--version`）可在任意目录查看。`handbook`、`project-state` 和 `plan-toolkit` 向上查找 `.agents/harness.json` 来确定项目根。`harness-install` 以当前目录为项目根。

## 验证、构建与发布

仓库根目录的 [tasks.py](../tasks.py) 封装了跨平台开发、构建、验收与发布入口（零额外依赖，`python tasks.py --help` 查看全部子命令）：

```sh
python tasks.py setup-hooks            # 启用本地 .githooks/ 分支与标签保护钩子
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

分发层次与安装归属见[架构说明](../skills/toolkit-steward/references/architecture.md#5-包层次与分发边界)与[全局安装指引](../skills/toolkit-steward/references/deployment.md)：

1. **安装全局 CLI 与 core Skill**。用 `uv tool install -U trigrams-toolkit` 安装或更新统一 Python 包。core Skill 默认从 `main` 正式版通道安装：`npx skills add LINEBARRELS/trigrams-toolkit/skills --skill '*' -g`。如需尝鲜 GitHub Pre-release 测试版或追随 `dev` 开发分支，在路径末尾附加 `#<tag>` 或 `#dev`（例如 `npx skills add LINEBARRELS/trigrams-toolkit/skills#v0.9.0-beta.1 --skill '*' -g`）。Node.js 与 `npx` 遵循当前 Vercel skills 的运行要求。
2. **项目配置、接入与扩展管理**。以全局 `toolkit-steward` 为入口，加载 `core:workbook:project-setup`（[项目配置与接入](../skills/workbook/workbooks/project-setup/WORKBOOK.md)），优先按需完成基础配置核对、目录骨架搭建与项目级核心文档维护三大核心工作，再按需叠加扩展管理或在明确要求时产出存量迁移清单。如需安装官方扩展 Skill（如 `game`、`toolkit-maintenance`），在目标项目根运行 `npx skills add LINEBARRELS/trigrams-toolkit/extensions/<extension>/skills --skill '*'`（测试版同样可在末尾附加 `#<tag>` 或 `#dev`；Claude Code 附加 `-a claude-code`），再由 `harness-install` 预览并应用装配，并按项目路径读取 `extension-setup-<extension>/SKILL.md` 叠加增量。应用装配时会自动检查并补齐目标 `agent` 的全局 `answer-me-with-html`、`smell-check`。

工具契约与命令细节见[装配协议](../src/trigrams_toolkit/resources/installation/PROTOCOL.md)及 [Project State 协议](../src/trigrams_toolkit/resources/state/PROTOCOL.md)。
