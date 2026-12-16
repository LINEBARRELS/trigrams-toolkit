# 工具包维护与发布

本文件维护 Trigrams toolkit 源码仓库的开发、校验与发布说明。体系设计与分发层次见[架构说明](../skills/toolkit-steward/references/architecture.md)，开发环境准备与项目接入见[开发与接入](getting-started.md)。

## 唯一维护源

下列路径相对工具包仓库根：

| 组件 | 维护位置 | 说明 |
| --- | --- | --- |
| 通用 Skill | `skills/<name>/` | 维护 `SKILL.md`、私有脚本和参考说明。保留 Skill 名称与调用方式 |
| core 资料 | `docs/knowledge/` | [资源清单](knowledge/resources.json)声明 `principles/`、`judgements/` 与 `workbooks/`。三个资源根下的正文、参考资料和模板随 CLI 包发布 |
| 扩展 Skill | `extensions/<extension>/skills/` | setup 的 `assets/extension.json`、`principles/`、`workbooks/` 携带资源 |
| CLI 包 | `src/trigrams_toolkit/` | 项目上下文、Registry、Plan、资料与安装服务 |
| 核心类型 | `src/trigrams_toolkit/resources/state/core-types.json` | 唯一类型声明；通过包资源读取 |
| 源码索引 | [toolkit.json](../toolkit.json) | `core.manifest` 指向 `docs/knowledge/resources.json`。各扩展仍使用自己的清单 |

修改维护源时，同步更新实际调用方、契约与说明。workbook、principle、judgement 的身份、头信息和加载语义见[架构说明](../skills/toolkit-steward/references/architecture.md)。历史 Plan、Task 与交付证据保留原样。

### 维护 core 资料

在仓库根使用本仓的可编辑安装。`handbook` 直接读取正式知识库。调研与候选稿留在 `docs/research/`，临时演练文件放在 `.tmp/`。

**原则与场景判断**

1. 用户显式调用 [principle-maintenance](../skills/principle-maintenance/SKILL.md) 后，调研项目实践，核对现有原则与实际使用方。
2. 在 `docs/research/principle-drafts/<scope>/<name>.md` 起草。若涉及场景判断，核对 `docs/knowledge/judgements/<name>/JUDGEMENT.md` 中的问句和分支。调整分支时一并核对 `judgementBranches` 引用与候选清单。
3. 用户审定正文和身份后，运行 `handbook import-principle FILE --scope SCOPE --name NAME`。修订已有原则时加 `--replace`。
4. 核对返回的 `core:principle:<scope>/<name>` 和 `docs/knowledge/principles/<scope>/<name>/PRINCIPLE.md`。普通项目仍使用 `project:` 身份和 `docs/resources.json`。

**工作方法**

1. 按 [core:workbook:meta](knowledge/workbooks/meta/WORKBOOK.md) 调查已有方法的缺口，选定代表性工作。可在 `docs/research/workbook-drafts/<name>/` 保存调研资料与候选稿。
2. 用代表性工作演练候选方法的正常流程，再模拟输入缺失或工具故障，检查交接与验收。
3. 定稿后将正文写入 `docs/knowledge/workbooks/<name>/WORKBOOK.md`，按相对路径放置附件。修订时沿用原 ID。

运行 `handbook validate` 核对来源和引用，再用 `handbook load <ID>` 复核正文。需要打开原文时，可运行 `handbook locate <ID>`，以 `entryPath` 所在目录为起点读取相对附件。

### 旧 CLI 兼容材料

Vercel skills 默认读取 `main` 的 `skills/`。旧 CLI 从全局 Skill 目录读取 core，生成文件与正式知识库共用同一资源版本。

| 正式知识库 | 生成位置 |
| --- | --- |
| `docs/knowledge/principles/` | `skills/principles/principles/` |
| `docs/knowledge/judgements/` | `skills/principles/judgements/` |
| `docs/knowledge/workbooks/` | `skills/workbook/workbooks/` |
| `docs/knowledge/resources.json` | `skills/resources.json`，资源根按旧目录布局换算 |

同步时，工具用 Git `HEAD` 中的正式原文和旧副本核对文件归属。连续同步尚未提交的改动时，也可用 `.tmp/core-skill-copies.json` 中的上次写入摘要核对。摘要无需提交。

若同步报告本地修改、额外文件或目录链接，先保留改动并核对归属。将应保留的正文修订合入正式知识库，移开冲突文件后再同步，不要直接覆盖。

1. 修改正式知识库后，在仓库根运行 `python tasks.py sync-core-skills`，重新生成兼容材料。
2. 运行 `python tasks.py check`，核对派生清单、目录、文件字节与相对路径，包括隐藏模板。检查只读。发现差异时，先核对正式原文，再重新生成。
3. 将原文和生成结果一同提交。构建 CLI 包时只从正式知识库收集清单和三个资源根，不打包兼容副本、研究草稿、扩展快照或项目私有资料。

## 验证

Python 源码需 3.11+，通过 `python -m pip install -e '.[dev]'` 安装可编辑包、运行依赖和开发检查工具。依赖与四个标准命令在 `pyproject.toml` 单点声明。

```sh
python tasks.py check
```

底层分别调用 `scripts/verify_toolkit.py`、`scripts/check_protocols.py` 与 `python -m mypy`。前两个脚本只读校验源码资料、兼容材料、Skill 元数据、Schema 引用闭包与命令声明。

| 改动范围 | 验证方式 |
| --- | --- |
| Skill、资料和说明 | `python tasks.py check` 及实际加载；纯文字改动无需新增代码测试 |
| core 资料、附件和清单 | [生成并校验兼容材料](#旧-cli-兼容材料)，运行 `tests/test_core_distribution.py` 和受影响的资料测试，按下方打包与发布要求验证归档内容 |
| Plan 与 handbook | `tests/runtime/` 中相关行为测试 |
| 安装、归档与源码校验 | `tests/` 中相关定向测试 |
| 多工具协作 | `tests/test_source_acceptance.py`。从临时项目根调用当前源码，覆盖资料、Registry、Plan 与安装归属 |
| Project State | `tests/test_project_state.py` 与 `tests/test_project_paths.py`；覆盖身份、文稿保真、锁与平台路径 |
| 打包与发布 | `python tasks.py check-release --tag <tag>` 核对对应的版本和更新记录。CLI 包使用 `python tasks.py build` 构建，再用 `python tasks.py verify-package` 隔离验收。 |

多工具协作测试和 `verify-package` 的业务验收会演练存量项目升级与回退。本地 Git 仓库应包含标签 `vcli-0.7.0`、`v0.9.0` 和迁移前的提交 `f9d5f65570ea`。[旧版本样本](../tests/upgrade_baseline.py)从这些对象导出临时副本，不切换工作分支。仅安装和使用 CLI 无需检出仓库。

过程回执放在 `.tmp/`。记录平台、Python 版本、已运行的命令与未验证范围。源码与安装包验收使用隔离的 Skill 目录和临时项目，覆盖无 Skill 时的 core 加载、快照装配、项目与全局依赖补齐及旧记录兼容。包验收隔离 uv 工具目录、bin、缓存及宿主 `PYTHONPATH`。从项目外检查帮助与版本，在隔离项目根验证标准入口和 Bash／pwsh 参数传递。

## CI 与发布

仓库采用 `dev`（日常集成）+ `main`（正式发版）双分支策略。日常校验与标签发布使用独立工作流，隔离只读检查与发布权限。分支职责与合并策略见[参与维护](../CONTRIBUTING.md#分支与合并模型)。

### 版本来源

| 发布对象 | 版本来源 | 更新记录 | Git 标签 |
| --- | --- | --- | --- |
| 工具包 Skill 与资源 | `toolkit.json`、`docs/knowledge/resources.json` 和各扩展清单（SemVer） | [工具包更新记录](../CHANGELOG.md) | 正式版 `vX.Y.Z`；测试版 `vX.Y.Z-<pre>`（如 `v0.9.0-beta.1`） |
| CLI 包及随包交付的 core 资料、协议与类型 | `pyproject.toml` 的 `[project].version`（PEP 440） | [CLI 更新记录](cli-changelog.md) | `vcli-X.Y.Z` |

两个版本号各自递增。四个 CLI 的 `--version` 读取 CLI 包版本。数据协议和运行状态的版本字段由各自契约维护。

`python tasks.py bump X.Y.Z` 同步工具包、core 和扩展清单的版本，并更新派生清单 `skills/resources.json`。`--target cli` 只更新 Python 包版本。历史标签沿用发布时的版本含义。

仅修订 Skill 或扩展时，可单独发布工具包。修订 core 原文或附件时，随工具包交付旧 CLI 的兼容材料，并发布 CLI 包让新版 CLI 用户取得新内容。单独升级 Skill 不会更新已安装 CLI 包内的 core。依赖新 CLI 能力的 Skill 应在该 CLI 发布后再合入 `main`。兼容用法和回退条件见[安装与升级](getting-started.md#存量项目升级与回退)。

### 日常与候选校验（`.github/workflows/ci.yml`）

`.github/workflows/ci.yml` 使用 `contents: read` 权限，在 Ubuntu 与 Windows 的 Python 3.11／3.13 矩阵上运行以下检查。

- **日常 PR 检查（`base != main`）**：运行 `mypy`、`scripts/verify_toolkit.py`、`scripts/check_protocols.py` 及 `tests/`、`tests/runtime/` 测试。
- **发版 PR（`base == main`）**核对工具包和 CLI 的正式版本声明（`--stable-only`，禁止预发布版本进入 `main`）及更新记录，并运行源码检查与测试。涉及 CLI 包内容、构建或验收流程时，再构建直接 wheel、sdist 与由 sdist 生成的 wheel，并跨平台隔离验收。打包输入包括 `toolkit.json`、`scripts/build_core.py` 和正式知识库。仅改资源清单或一份隐藏模板也会触发打包验收。
- **手动与定时检查**运行源码检查、测试和隔离包验收。定时检查在 `origin/dev` 过去 24 小时有提交时检出 `dev`。

`PR checks` 汇总 PR 的四组平台检查。四组均成功时，`PR checks` 才通过。

### 工具包自动发布（`.github/workflows/release-toolkit.yml`）

工作流响应两类工具包标签，核对分支归属并用 `python tasks.py check-release` 校验版本、清单与 `CHANGELOG.md` 对应条目，再复用已有标签创建 GitHub Release（同一标签已有 Release 时跳过创建）：

- **正式标签（`vX.Y.Z`）**：标签提交应位于 `origin/main` 历史中，校验 `--stable-only`，创建的 GitHub Release 标记为 `Latest`。
- **测试标签（`vX.Y.Z-<pre>`，如 `v0.9.0-beta.1`）**：标签提交可位于 `origin/dev` 或 `origin/main` 历史中，创建的 GitHub Release 标记为 `Pre-release`（不修改 `Latest`）。默认 `npx skills add` 仍从 `main` 读取正式版，测试用户可通过 `#<测试标签>` 选择安装测试版。

### CLI 自动发布（`.github/workflows/release.yml`）

推送 `vcli-X.Y.Z` 标签后，GitHub Actions 使用 PyPI Trusted Publishing 发布 CLI 包。

1. **`build` 作业**校验标签提交位于 `origin/main` 历史中，再核对标签、`pyproject.toml` 和 CLI 更新记录。`python tasks.py build` 构建 sdist、wheel 与校验用直接 wheel。
2. **`verify` 作业**在 Ubuntu 与 Windows 的 Python 3.11／3.13 矩阵上下载 `build` 产出的同一批包，并执行 `python tasks.py verify-package`。合并前的四组平台作业负责源码静态检查和源码测试。
3. **`publish-pypi` 作业**：仅在 `build` 与全部 `verify` 矩阵通过后运行；该作业绑定 GitHub Environment `pypi`，仅申请 `id-token: write` 权限，通过 `pypa/gh-action-pypi-publish` 使用 OIDC Trusted Publishing 上传已验收的 `dist/` 发行包并附带 PEP 740 数字证明。

#### 首次启用仓库保护与 Trusted Publishing

1. 在 GitHub 仓库 `Settings -> Rules -> Rulesets` 中建立两条规则：
   - **分支规则（`main`）**：禁止直接推送与强制推送，要求通过 PR 合并，并将 GitHub Actions 的 `PR checks` 设为必过状态检查。
   - **标签规则（`v*`）**：仅允许仓库管理员或发布维护者创建与删除，禁止强制更新。
2. 在 PyPI 项目设置（`https://pypi.org/manage/project/trigrams-toolkit/settings/publishing/`）中登记 GitHub Publisher：

| 字段 | 值 |
| --- | --- |
| Owner | `LINEBARRELS` |
| Repository name | `trigrams-toolkit` |
| Workflow name | `release.yml` |
| Environment name | `pypi` |

3. 在 GitHub 仓库的 `Settings -> Environments` 中创建环境 `pypi`。部署规则应允许 `vcli-*` 标签，现有的 `v*` 规则也覆盖这些标签。

#### 发布工具包测试版（Pre-release）

测试版在 `dev` 上发布，不合入 `main`，不影响默认正式版安装：

1. 在 `dev` 上更新工具包预发布版本：`python tasks.py bump X.Y.Z-beta.1`。
2. 在 `CHANGELOG.md` 中新增 `## X.Y.Z-beta.1` 节。
3. 运行 `python tasks.py check` 和 `python tasks.py check-release --tag vX.Y.Z-beta.1`。
4. 将提交推送到 `origin/dev`。
5. 在 `dev` 的该提交上创建并推送附注标签：
   ```sh
   git tag -a vX.Y.Z-beta.1 -m "Prerelease vX.Y.Z-beta.1"
   git push origin vX.Y.Z-beta.1
   ```

推送后，`Release Toolkit on GitHub` 自动创建标记为 `Pre-release` 的 GitHub Release。测试结束转正式版时，在 `dev` 上执行 `python tasks.py bump X.Y.Z`、整理 `CHANGELOG.md` 的 `## X.Y.Z` 节，再按下方正式版流程经 PR 合入 `main` 并打 `vX.Y.Z` 标签。

#### 发布正式版本步骤

1. 在 `dev` 上更新待发布对象的正式版本。发布工具包时运行 `python tasks.py bump X.Y.Z`。发布 CLI 时运行 `python tasks.py bump X.Y.Z --target cli`。
2. 在对应的更新记录中新增 `## X.Y.Z` 节。
3. 运行 `python tasks.py check` 和 `python tasks.py check-release --tag <tag> --stable-only`，其中 `<tag>` 使用上表中该发布对象的正式标签格式。
4. 将提交推送到 `dev`，向 `main` 提交发版 PR。
5. 等待 `PR checks` 通过，再使用 **Merge Commit** 或 Fast-Forward 合并。
6. 切换到 `main` 并拉取发版提交。从该提交创建并推送对应的附注标签。
   ```sh
   git checkout main
   git pull --ff-only origin main
   git tag -a <tag> -m "Release <tag>"
   git push origin <tag>
   ```

工具包标签触发 `Release Toolkit on GitHub` 工作流。CLI 标签触发 `Release to PyPI` 工作流，跨平台验收通过后上架 PyPI。

如需本地试发 TestPyPI 或应急手动上传，可使用 `python tasks.py publish --test`（或 `--dry-run` 预演）。
