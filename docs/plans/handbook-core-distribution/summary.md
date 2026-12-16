---
plan-type: agile
status: pending
---

# 核心资料随 CLI 发布与存量项目兼容升级

## 工作内容

将 core 资料迁入工具包自身的正式知识库，随 Python CLI 包发布。Skill 可装在项目内或全局。已接入项目沿用现有命令、资料和工作流程。

## 正式依据

- [模块协作](../../../DEVTECH.md#模块协作)与 [CLI 工具层](../../ARD.md#cli-工具层)界定四个 CLI 的职责与现有登记身份。
- [handbook 的资料来源与身份](../../implementation-specs/handbook.md#资料来源与身份)及[命令协议](../../../src/trigrams_toolkit/resources/handbook/PROTOCOL.md#命令)界定目录、加载和入库行为。
- [装配生命周期](../../implementation-specs/harness-install.md#生命周期与驱动机制)及[快照与归属](../../../src/trigrams_toolkit/resources/installation/PROTOCOL.md#快照与归属)界定安装记录和受管文件的写入边界。
- [project-state 核心契约](../../implementation-specs/project-state.md#核心契约与代码声明)约束项目声明和扩展类型的读取。
- [唯一维护源](../../maintenance.md#唯一维护源)与[版本来源](../../maintenance.md#版本来源)记录迁移前的分发边界。S01 先修订涉及变更的契约。

## 验收标准

### 必需产物与验收判据

| 验收对象 | 通过条件 |
| --- | --- |
| 核心资产 | 对照 `f9d5f65570ea`，逐项比对 49 条 principle、2 份 judgement、4 份 workbook 与 11 个配套文件。源码、sdist 和两种 wheel 均只变更资源根，保留各根下的相对路径和文件字节。 |
| 资源身份与行为 | 55 个 `core:` ID 完全一致，扩展和项目身份不变。用同一组资料复验短名与歧义、场景分支、跨来源引用、批量加载顺序与去重。原命令、参数、响应结构和失败语义保持兼容，来源路径反映实际位置。 |
| 存量项目 | 升级后直接继续在途工作，无需重新接入、重装 Skill、同步扩展或改写引用。升级和查阅不改动安装记录及修订号、扩展快照、项目声明、本地修改、登记状态与在途 Plan。已完成的 Plan 和审核证据保持原样。 |
| 独立使用 | 仅安装 CLI 即可读取 core。全局安装继续可用。选择项目级安装时，接入和扩展装配均不向全局 Skill 目录写入文件。 |

### 验证方式

1. 运行 `python tasks.py check`。按[定向验证矩阵](../../maintenance.md#验证)运行源码目录、handbook、装配、项目状态和发布检查涉及的测试。
2. 运行 `python tasks.py build` 和 `python tasks.py verify-package`。隔离用户目录与源码路径，在仓库外验收安装包。分别覆盖无 Skill、仅项目 Skill、已有全局 Skill 的环境。
3. 用 `vcli-0.7.0` 和 `v0.9.0` 建立可复现的旧项目。按 S06 演练升级，在同一项目中对照升级前后的查询结果和文件差异。过程输出放入 `.tmp/`。

## 附加调度规则

<schedule-rule>
按本次工作类型确定推进方向与验收重点（向执行者派发工作时可按需随附作为增强指导）：

| 工作 | 方法与验收重点 |
| --- | --- |
| 功能 | 沿入口、状态与消费者核对设计，复用既有能力；明确新增代码功能逻辑、边界处理和兼容要求，再实现可观察结果 |
| 修复 | 用最小代表场景复现期望与实际的差异，定位原因；修复后重验原场景、相关边界与消费者 |
| 重构 | 明确应保留的行为、公开契约及当前验证依据；按独立可验证范围改结构，持续核对行为与兼容性 |

核心架构 Stub 按“框架搭建 → 架构检查点审核 → 逻辑装填”两阶段推进，最终统一进入 Plan 总体终验：
1. 框架搭建完成后，先派发独立架构检查点审核；
2. 架构审核通过后，再推进逻辑装填；需消费完整行为的下游工作应等待上游装填就绪；
3. 逻辑装填阶段默认由开发自验推进，仅在高风险节点按需触发过程审核，全部就绪后统一执行 Plan 总体终验。
</schedule-rule>

<exec-rule>
执行编程工作时，遵循“先确立框架契约、再填充具体逻辑与算法”的流程，完成后重验目标行为及受影响消费者，并清除代码中已失效的待办注释。

使用 principles skill 按需加载原则：

| 涉及内容 | scope |
| --- | --- |
| 选择抽象方式，判断是否需要接口或扩展点 | `programming-design-abstraction` |
| 确定状态归属、不变量或派生关系 | `programming-design-state` |
| 划分模块职责，确定公开接口与依赖边界 | `programming-design-module` |
| 组织目录、源文件与模块入口 | `programming-design-repo` |
| 声明类型、属性、常量或公共签名 | 目标编程语言的 scope：`programming-csharp`、`programming-python`、`programming-typescript-javascript` |

除单文件微小修补外，加载 `core:principle:programming-workflow/trace-source-declarations-to-plan-stubs` 维护 `@plan-stub` 注释。

模块内有沉淀价值的局部经验时，可在模块所在目录用 `KNOWLEDGE.md` 记录简短、内聚的非强制建议；内容应聚焦模块内部，不外链模块外代码。

Stub 开发分为框架搭建与逻辑装填两阶段：框架搭建阶段仅交付代码骨架、类型声明、公共契约与 TODO 注释，不提前混入业务逻辑实现；待架构审核通过后，再于逻辑装填阶段补全具体实现。两阶段边界参考如下：

| 交付对象 | 框架搭建阶段确定的内容 | 逻辑装填阶段完成的内容 |
| --- | --- | --- |
| 服务或模块接口 | 职责、公开签名、输入输出与失败语义 | 业务逻辑、边界处理与消费者调用行为 |
| 数据格式与转换边界 | 字段、类型、约束及解析或转换入口 | 解析、校验、转换与真实数据处理 |
| 扩展点或处理流程 | 扩展接口、生命周期、调用顺序与依赖 | 调度、具体处理与组合行为 |
</exec-rule>

<review-rule>
- **实测验证优先**：以真实代码、linter 与运行验证为裁决依据，不以阅读代码或交付报告替代实测。Plan 总体终验应独立运行相关测试与回归测试，并以使用方视角实跑跨 Stub 集成与端到端场景（关键证据按需归档至 `evidence/`）；触发架构检查点等过程审核时，针对当前检查点目标独立运行编译、类型检查或定向测试。未运行项列明范围与原因。
- **底线审计克制**：代码审查聚焦契约、所有权、高风险底线（安全、性能成本、并发、失败恢复）与所选相关 principle。

**架构检查点审核（框架搭建阶段）**　加载 `programming-review` 全部 principle 及当前编程语言 principle，复核框架边界、契约与所选原则，确认未提前混入业务逻辑，并通过编译、导入或类型检查确认框架可用。本阶段不替代终验。

**Plan 总体终验**　加载当前编程语言 principle（及尚未覆核的 `programming-review` 原则），独立实测目标行为、边界处理、受影响消费者与跨 Stub 集成场景，并按调用行为复核契约与所选原则。
</review-rule>

## Stub 清单

- [ ] `S01` 固定升级基线与分发契约
- [ ] `S02` 从正式知识库构建核心资料包
- [ ] `S03` 统一资料发现、入库与原文定位
- [ ] `S04` 让项目级安装与全局安装独立可用
- [ ] `S05` 迁移原文并切换维护与发布入口
- [ ] `S06` 演练存量项目升级与回退

### S01 固定升级基线与分发契约

- **内容范围与产物**　先在 `tests/` 和 `tests/runtime/` 建立迁移前的资产清单、命令对照与存量项目样本。再修订 handbook、harness-install 的 Spec 和随包协议，同步 DEVTECH 与 ARD，沿用现有登记 ID。
- **交接约定**　由清单显式声明工具包源码中归属 core 的资源根。普通项目保持 `project` 默认归属。明确源码、安装包和显式 `packages` 的选用条件，以及 `--agent` 和旧版安装记录的兼容语义。禁止按仓库名猜测来源。
- **验收要点**　旧版本可独立复现基线。明确只升级 CLI、先升级 Skill 和分别回退时可用的资料来源。将旧 CLI 仍依赖的 Skill 目录及附件列入过渡期兼容契约。

### S02 从正式知识库构建核心资料包

- **前置依赖**　S01
- **内容范围与产物**　通过 `pyproject.toml`、`MANIFEST.in`、`tasks.py` 和 `scripts/check_package.py` 完成资源收集与包内容校验。以临时目录演练目标布局，交付可供 S03 读取的包内资源和清单。S05 统一移动正式原文。
- **过程审核检查点**　核对清单归属、构建输入、包内布局和运行时读取契约。构建从唯一维护源取材，不在源码目录生成第二份可编辑正文。
- **验收要点**　直接构建与从 sdist 构建的 wheel 携带相同的资料。包含 `project-setup` 的参考资料及 `.gitignore`、`.ignore`、`.rgignore` 模板。排除草稿、项目私有资料与扩展快照。
- **补充 principle**　`toolkit-maintenance:principle:maintenance-tooling/keep-static-contracts-and-schemas-closed`

### S03 统一资料发现、入库与原文定位

- **前置依赖**　S02
- **内容范围与产物**　调整 `src/trigrams_toolkit/handbook/` 的源码目录、运行时发现与原则入库。同步命令声明、Schema 和 `project-state` 的声明读取。增加只读的 `handbook locate <ID>`，保留 `load` 的原有输出和用法。
- **过程审核检查点**　检查来源选择、身份派生和写入目标。源码开发与可编辑安装可直接读取修改。普通项目不能借同名文件覆盖包内 core，入库不能写入安装包。
- **验收要点**　同一环境只发现一份 core，残留的全局资料不影响结果。分别演练原则创建、替换及失败保护。工具包源码入库后立即可按 `core:` ID 加载，普通项目仍使用 `project:` ID。定位结果在命令退出后仍可用于打开原文和相对附件。

### S04 让项目级安装与全局安装独立可用

- **前置依赖**　S03
- **内容范围与产物**　调整 `src/trigrams_toolkit/installation/` 及宿主 Skill 寻址。装配预览与运行时共用 core 解析规则。让 `answer-me-with-html`、`smell-check` 的补齐遵守所选安装范围，保留已有全局接入方式。
- **过程审核检查点**　核对安装范围的选择、既有调用默认值、预览与应用的写入边界。保留显式来源、确认、冲突保护和失败恢复。
- **验收要点**　覆盖 Codex、Claude Code、Pi 的宿主目录。预览保持离线只读。旧快照仅在显式装配时更新，项目内依赖可用时不重复安装。
- **补充 principle**　`toolkit-maintenance:principle:maintenance-extension/separate-extension-source-from-installed-snapshot`

### S05 迁移原文并切换维护与发布入口

- **前置依赖**　S04
- **内容范围与产物**　将原 `skills/principles/` 下的 `principles/`、`judgements/` 和 `skills/workbook/` 下的 `workbooks/` 移入 `docs/knowledge/` 的同名子目录。同步 `toolkit.json`、资源清单、源码校验与版本检查。保留 Skill 名称、触发条件与调用方式。
- **过渡期分发**　从唯一维护源生成旧 CLI 所需的兼容材料，随 Vercel skills 实际读取的 `main` 分支 `skills/` 目录交付。验证旧目录内容与源文件一致。新版 Skill 在旧 CLI 上沿用原有读取方式，不强制调用 `locate`。本次保留旧入口。
- **维护流程**　沿用原则调研、草稿审定和正式入库流程。明确 workbook 调研、候选演练和定稿目录。更新项目入口、Skill 调用指引、安装与发布文档。适配路径和安装范围的说明放在调用方，不改核心资产正文。
- **验收要点**　按 S01 基线核对移动结果，检查现行调用方。用新入口打开 `project-setup` 的参考资料和模板。更新 `.github/workflows/ci.yml` 的打包输入范围，验证仅修改一个模板或资源清单的发版 PR 也会触发构建与隔离验收。
- **补充 principle**　`toolkit-maintenance:principle:maintenance/keep-one-authoritative-source-per-rule`、`toolkit-maintenance:principle:maintenance/keep-reference-chains-reachable-and-complete`

### S06 演练存量项目升级与回退

- **前置依赖**　S05
- **内容范围与产物**　扩展 `tests/test_source_acceptance.py` 和隔离安装验收。使用含扩展、项目自建资料和进行中 Plan 的旧项目副本，分别演练先升级 CLI、先升级 Skill、两者均升级及回退。交付兼容结果、发布顺序与回退条件。
- **交错升级**　先更新 Skill 时，用候选分发内容完整替换隔离环境内的旧 Skill 目录，排除旧文件残留。使用旧 CLI 验证资料加载和附件读取。先更新 CLI 时，保留旧 Skill，确认新版 CLI 只加载包内 core。
- **验收要点**　各步骤沿用旧命令加载已有 ID、校验资料与登记关系、读取在途 Plan，并在副本中继续一次原工作。区分升级造成的写入与用户主动操作的预期写入。任一升级顺序丢失资源、改变身份或要求项目迁移时，停止切换并修复后重验。本 Plan 不执行线上发布。
