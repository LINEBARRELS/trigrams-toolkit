<div align="center">

`图难于其易，为大于其细。`

![水墨山雾中，白衣龙娘在山崖上运功，墨迹随掌势展开](docs/assets/trigrams-banner.webp)

# Trigrams toolkit

面向各类工作的 **Agent 工具包**。<br>
让 Agent 理解项目约定，复用团队的判断标准和工作方法。

[![CLI PyPI 版本](https://img.shields.io/pypi/v/trigrams-toolkit?style=flat&label=CLI%20PyPI&color=386964)](https://pypi.org/project/trigrams-toolkit/)
[![MIT License](https://img.shields.io/badge/license-MIT-386964?style=flat)](LICENSE)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-386964?style=flat)](pyproject.toml)

[快速开始](#快速开始) · [日常工作](#让-agent-开始工作) · [复用项目经验](#复用项目经验) · [Core Skill](#core-skill) · [参与开发](CONTRIBUTING.md)

</div>

## 快速开始

### 安装 CLI

准备好 `uv` 和 Python 3.11+。CLI 包自带核心资料，安装后即可查阅。

```sh
uv tool install -U trigrams-toolkit
handbook list --kind workbook
```

### 为 Agent 安装核心 Skill

准备好能运行 `npx` 的 Node.js。在目标项目根运行以下命令，仅为该项目安装 Skill。

```sh
npx skills add LINEBARRELS/trigrams-toolkit/skills --skill '*'
```

如需跨项目使用，在命令末尾加 `-g` 全局安装。已有项目可直接升级 CLI，继续使用原有 Skill、资料 ID 和扩展快照。详见[安装与升级](docs/getting-started.md#目标安装与项目接入)。

### 接入目标项目

在项目目录中打开 Agent，告诉它你希望保留什么、补齐什么。

```text
请用 toolkit-steward 帮我接入 Trigrams toolkit，依赖 Skill 只装在项目内。
先看看现有的目录、项目文档和开发约定，告诉我还缺什么。
保留已有内容，按需补齐配置和文档入口，让后续工作能找到相关设计与规则。
```

## 让 Agent 开始工作

<sub>随势布阵</sub>

接入后，直接把目标和相关资料交给 Agent。以应用的主题设置为例，看看同一个功能在不同阶段可以怎样推进。

### 设计已定，照着 Spec 开发

如果设计文档（Spec）已经写清了预期行为，给出文档路径和验收条件就能开工。

```text
按 docs/implementation-specs/preferences.md 实现主题偏好的保存与读取。
沿用项目现有的配置模块。验证首次启动时使用默认主题。
切换主题后重启应用，确认上次的选择仍然生效。
```

### 方案未定，先讨论取舍

用 `/architect` 对照现有架构和项目约定，找出会影响实现的设计选择。

```text
/architect 我们准备支持多个工作区。主题偏好应该跟随用户，还是跟随工作区？
结合现有配置模块，比较两种方案对工作区切换和旧配置迁移的影响。
先讨论取舍，等我确认后再更新 Spec。
```

### 工作需要交接，按阶段验收

如果迁移和界面改造要分期交付，可用 Plan 记录依赖、进度和验收依据。

```text
/to-plan 根据定稿的多工作区设计安排交付。
先验证旧配置能安全迁移，再接入工作区切换界面。
写清楚下一位开发者如何验证迁移结果。
```

确认后，用 `/execute-plan` 组织执行和独立审核。

![雨后梯田里，穿靛青汉服的猫娘移开石板，水从田埂缺口流入下一畦](docs/assets/trigrams-terraces.webp)

## 复用项目经验

<sub>以爻成卦</sub>

假设团队决定让主题跟随用户，以免切换工作区时界面忽明忽暗。用 `/decision-maintenance` 记下这个取舍。下次有人提出为每个工作区单独设置主题时，Agent 就能查到原方案要解决的问题。

对于会反复遇到的问题，工具包提供三类可单独查阅的资料。

| 资料 | 用途 | 仓库中的例子 |
| --- | --- | --- |
| **principle** | 提供判断标准和适用条件 | [什么时候值得引入一层抽象？](docs/knowledge/principles/programming-design-abstraction/require-a-concrete-reason-for-abstraction/PRINCIPLE.md) |
| **judgement** | 根据当前场景筛选可能适用的原则 | [这次修改沿用已有模块边界，还是要重新划分职责？](docs/knowledge/judgements/codebase-change-strategy/JUDGEMENT.md) |
| **workbook** | 记录一类工作的做法、交接要求和验收标准 | [如何从 Git 历史整理关键变更？](docs/knowledge/workbooks/git-history/WORKBOOK.md) |

例如，审查偏好设置的实现时，可以让 Agent 针对一个具体选择给出判断。

```text
请用 principles 查阅项目中关于抽象和模块边界的原则。
这次为主题设置新增了一个存储接口。它承担了什么职责？
对照实际调用方和项目现有的配置模块，说明保留或移除它各有什么代价。
```

编程以外的工作也能这样积累经验。比如，博物馆试行新导览路线后，可以把现场验证过的做法整理成[项目 workbook](docs/knowledge/workbooks/meta/WORKBOOK.md)。下次换一位负责人带队，也知道该怎样核对志愿者排班、记录拥堵点，以及根据哪些反馈决定是否扩大试行范围。

## Core Skill

| 我想做什么 | 可用的 Skill |
| --- | --- |
| 咨询工具包用法、诊断环境或接入项目 | [`toolkit-steward`](skills/toolkit-steward/SKILL.md) |
| 查阅判断标准和工作方法 | [`principles`](skills/principles/SKILL.md) · [`workbook`](skills/workbook/SKILL.md) |
| 讨论架构、划分模块职责或维护 Spec | [`architect`](skills/architect/SKILL.md) |
| 将编程原则转成编译器、Linter 或依赖检查规则 | [`program-guard-setup`](skills/program-guard-setup/SKILL.md) |
| 从源码审查模块耦合，生成可视化矩阵报告 | [`axiomatic-audit`](skills/axiomatic-audit/SKILL.md) |
| 记录设计决策、提炼项目原则（仅限手动调用） | [`decision-maintenance`](skills/decision-maintenance/SKILL.md) · [`principle-maintenance`](skills/principle-maintenance/SKILL.md) |
| 润色中文技术文档 | [`doc-polish`](skills/doc-polish/SKILL.md) |
| 核对设计与实现进度，整理下一步建议 | [`progress-report`](skills/progress-report/SKILL.md) |
| 制定计划、组织交付与审核 | [`to-plan`](skills/to-plan/SKILL.md) · [`execute-plan`](skills/execute-plan/SKILL.md) |

## 深入了解

- **安装与使用**　[项目接入与可选扩展](docs/getting-started.md#目标安装与项目接入) · [能力选用指南](skills/toolkit-steward/references/capabilities.md)
- **设计与决策**　[体系架构](skills/toolkit-steward/references/architecture.md) · [项目决策索引](docs/knowledge/decisions/index.md)
- **计划与交付**　[Agile 模式（默认）](skills/to-plan/references/agile/guide.md) · [Flow 模式](skills/to-plan/references/flow/guide.md)
- **参与开发**　[开发环境](docs/getting-started.md) · [贡献指南](CONTRIBUTING.md) · [工具包维护扩展](extensions/toolkit-maintenance/README.md) · [维护与发布](docs/maintenance.md)
- **更新记录**　[工具包](CHANGELOG.md) · [CLI](docs/cli-changelog.md)
- **许可**　[MIT License](LICENSE) · [第三方内容声明](THIRD_PARTY_NOTICES.md)
