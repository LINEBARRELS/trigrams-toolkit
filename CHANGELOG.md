# 更新记录

本页记录工具包版本，版本号以 `toolkit.json` 为准。CLI 版本以 `pyproject.toml` 为准，见 [CLI 更新记录](docs/cli-changelog.md)。

## 0.9.6

请先将 `trigrams-toolkit` 升级至 [CLI 0.9.4](docs/cli-changelog.md#094) 或更高版本，再更新 Skill。已有项目无需迁移登记数据。

- [architect](skills/architect/SKILL.md) 按任务读取设计探索、DEVTECH、ARD 或 Implementation Spec 规范。需要登记或生成可视化报告时，再加载对应说明。
- [登记核对](skills/architect/references/registry.md) 可在一次 `project-state find` 查询中重复传入 `--id`，批量核对多个实体。默认每页返回 20 条。
- [to-plan](skills/to-plan/SKILL.md) 和 [execute-plan](skills/execute-plan/SKILL.md) 仅在用户明确指定时调用。

## 0.9.5

- [architect](skills/architect/SKILL.md) 按文稿路径、名称、ID 或归属核对项目登记，减少全量列举。请先将 `trigrams-toolkit` 升级至 [CLI 0.9.3](docs/cli-changelog.md#093) 或更高版本，以使用 `project-state summary` 和 `project-state find`。
- [项目接入模板](docs/knowledge/workbooks/project-setup/assets/templates/.rgignore) 在 ripgrep 全仓检索时跳过项目登记索引。已有项目可在根目录 `.rgignore` 中添加 `/.project-state/state.json`，保留 Git 对索引的跟踪。

## 0.9.4

- [architect](skills/architect/SKILL.md) 支持在用户明确确认后，直接按已收敛的设计研究结论实施。Implementation Spec 可在编码前定稿，也可在完工后补写实现摘要和源码索引。
- [to-plan](skills/to-plan/SKILL.md) 可引用用户已确认的研究结论作为当次实施依据。未收敛的草稿仍留在研究目录。
- [toolkit-steward](skills/toolkit-steward/references/architecture.md) 同步说明何时可直接实施。已有设计依据写清预期行为和验收条件时，可省去单独创建 Plan 的步骤。本次无需升级 CLI。

## 0.9.3

- [原则查询](skills/principles/SKILL.md)按任务涉及的分类筛选候选。已知原则 ID 时可直接加载，分类未知时先查看分类清单。
- [principles](skills/principles/SKILL.md) 按完整 `resourceId` 复用当前上下文中仍适用的正文，包括工作方法随 `includes` 返回的原则，只补读缺少的正文。
- [玩法设计](extensions/game/skills/extension-setup-game/assets/workbooks/gameplay-design/WORKBOOK.md)按体验或规则分类查询。已有项目更新游戏扩展后，同步扩展快照即可采用新指引。本次无需升级 CLI。

## 0.9.2

- [doc-polish](skills/doc-polish/SKILL.md) 按用户要求润色、审校或精炼中文技术与产品文档。编写架构、决策、Plan、项目资料、Git 变更记录和游戏设计文档，或维护工具包时，均无需预先加载语言规范。
- 使用新版 CLI 的项目请同步升级至 [CLI 0.9.2](docs/cli-changelog.md#092)。已装配的工具包维护扩展需同步快照才能采用新规则。

## 0.9.1

建议先升级 [CLI 至 0.9.1](docs/cli-changelog.md#091)，再更新 Skill。已接入项目无需重新装配或同步扩展。若先更新 Skill，请保留全局 `principles` 和 `workbook`，旧 CLI 仍从这两个目录读取资料。[升级与回退](docs/getting-started.md#存量项目升级与回退)

- 核心 Skill 可[安装到项目内或全局](docs/getting-started.md#目标安装与项目接入)。项目级装配在每次预览中选择项目范围。已有全局接入可继续使用。
- 核心资料与附件迁入[正式知识库](docs/maintenance.md#维护-core-资料)。`principles` 和 `workbook` 仍分发旧 CLI 需要的[兼容材料](docs/maintenance.md#旧-cli-兼容材料)。保留原有 Skill 名称、资料 ID 和加载方式。

## 0.9.0

- 更新[日常工作示例](README.md)和[能力选用指南](skills/toolkit-steward/references/capabilities.md)。设计和验收条件明确时，可直接按 Spec 开发，按需查阅原则和工作方法。
- 精简 [Agile 规划](skills/to-plan/references/agile/guide.md)与[执行](skills/execute-plan/references/agile/guide.md)。用复选框提示进度，恢复工作时核对实际成果。过程审核按需安排，整份 Plan 仍须独立终验。
- [toolkit-steward](skills/toolkit-steward/SKILL.md) 在接手项目时按需引导。未接入项目也可使用已安装的全局原则和工作方法。普通咨询可直接回答。
- [项目接入](skills/workbook/workbooks/project-setup/WORKBOOK.md) 按实际需要维护配置、文档和目录。新版 `AGENTS.md` 模板常驻「项目术语」章节。采用新版 `.rgignore` 时，全仓搜索跳过 `docs/plans/` 和 `docs/archives/`，查阅时直接指定对应目录。
- 新增工具包测试版发布通道。正式版仍从 `main` 安装，测试版可[按标签选用](docs/getting-started.md#目标安装与项目接入)。

### 升级提示

- 移除 `how`、`why` 和 `effect`。可直接要求 Agent 调查现状、追溯决策或分析影响。升级时请清理旧安装中残留的同名入口和项目自定义调用。
- [principle-maintenance](skills/principle-maintenance/SKILL.md) 改为仅由用户显式调用，原则草稿经审定后入库。日常查阅仍使用 `principles`。
- 已有项目按需合并模板变更。使用扩展的项目更新扩展 Skill 后，可通过 `harness-install` 预览并同步快照。本次发布不改变 Python CLI 版本。

## 0.9.0-beta.1

- `execute-plan` 精简 Agile 模式调度与子代理约束。取消默认每 Stub 强制过程审核，收敛为必需的 Plan 总体终验与按需过程检查点审核；解绑 Stub 与开发子代理的 1:1 映射，将 `Sxx/` 降级为按需目录，并保留独立 `findings/Rxx.md` 问题单。[Agile 调度指引](skills/execute-plan/references/agile/guide.md) · [Agile 开发约束](skills/execute-plan/references/agile/dev-constraints.md) · [Agile 审核约束](skills/execute-plan/references/agile/review-constraints.md)
- `to-plan` 为 Agile `summary.md` 的 Stub 清单顶部新增标准 Markdown 复选框作进度提示，并明确中途接手或断点恢复时应核验真实工作区现状；常规 Agile Plan 改为规划自核为主、复杂场景按需派发独立质检。[Agile 规划指南](skills/to-plan/references/agile/guide.md)
- 同步精简编程开发、游戏开发与扩展维护 workbook，将局部规模调整为开发自验加统一终验、架构规模保留框架检查点审核，并移除顶部规模判定表的重复“推进方式”列与冗余强语气词。[编程开发 workbook](skills/workbook/workbooks/programming-development/WORKBOOK.md) · [游戏程序开发 workbook](extensions/game/skills/extension-setup-game/assets/workbooks/game-programming-development/WORKBOOK.md) · [扩展维护 workbook](extensions/toolkit-maintenance/skills/extension-setup-toolkit-maintenance/assets/workbooks/maintenance-extension/WORKBOOK.md)
- 新增工具包 GitHub Pre-release 测试版发布通道。在 `dev` 分支推送 `vX.Y.Z-<pre>` 标签可自动创建 Pre-release（不修改 `Latest`），`main` 发版 PR 门禁保持 `--stable-only`，默认 `npx skills add` 仍从 `main` 安装正式版，测试用户可通过 `#<tag>` 选用测试版。[维护与发布](docs/maintenance.md) · [工具包发布工作流](.github/workflows/release-toolkit.yml)

## 0.8.10

- `to-plan` 明确 Agile Plan 的 `summary.md` 应记录交付边界、依赖顺序和验收要求，并通过章节锚点引用正式设计。模板和审核指引将验收要点聚焦于跨 Stub 交付目标与高风险交接。[Agile 规划指南](skills/to-plan/references/agile/guide.md)

## 0.8.9

- `architect` 明确设计报告的取证依据。未实现或新修订的设计以设计文档为准。已实现部分可对照源码补充细节，并标明文档与实现之间的偏差。[设计报告指引](skills/architect/references/reports/report-guide.md)

## 0.8.8

- `architect` 补充核心功能算法的图示与公式写法。Implementation Spec 可将已实现且稳定的细节收敛为摘要和源码锚点，保留核心契约。设计报告可沿源码锚点呈现实现细节，并标明实现与设计的偏差。[Implementation Spec 指引](skills/architect/references/implementation-spec.md) · [设计报告指引](skills/architect/references/reports/report-guide.md)
- 编程开发 workbook 明确 Stub 审核应独立运行 Stub 内的测试，并核验相关回归测试。[编程开发 workbook](skills/workbook/workbooks/programming-development/WORKBOOK.md)

## 0.8.7

- `to-plan` 明确以正式设计文档为规划依据。Plan 应供后续执行者独立阅读，避免使用仅在当前对话中成立的临时编号或概念。[规划 Skill](skills/to-plan/SKILL.md)
- 仓库和项目初始化模板的 `.rgignore` 恢复 `docs/plans/` 与 `plans/` 的搜索可见性。[项目搜索模板](skills/workbook/workbooks/project-setup/assets/templates/.rgignore)

## 0.8.6

- `architect` 新增两份设计探索模板。需求或取舍尚未明确时，用 `frontier.md` 记录待决问题。边界明确后，用 `deep-dive.md` 比较方案、记录验证结果。DEVTECH、ARD 与 Implementation Spec 各有独立指引。[设计探索指引](skills/architect/references/design-exploration.md) · [架构设计 Skill](skills/architect/SKILL.md)
- 编程开发 workbook 要求审核者独立运行受影响的调用方和回归测试。Plan 终验从使用方视角验证跨 Stub 集成与端到端场景，并记录未运行的范围和原因。[编程开发 workbook](skills/workbook/workbooks/programming-development/WORKBOOK.md)

## 0.8.5

- `architect` 将 DEVTECH 的术语范围明确为跨模块技术术语，并移除对逐用例或工具名罗列与入参裁剪规则的单独禁令。[架构设计 Skill](skills/architect/SKILL.md)

## 0.8.4

- 新增 C# 热路径分配与拷贝、Attribute 与元编程两条原则。补充类型选型、泛型契约、静态分派和异步资源管理的评审要点。[C# 原则](skills/principles/principles/programming-csharp/)
- C# 门禁指引补充热路径分配、源生成、AOT 和裁剪的检查。异步检查新增 `ValueTask` 消费与类库 `ConfigureAwait` 规则。[静态分析与评审](skills/program-guard-setup/references/csharp/partial.md) · [静态分析](skills/program-guard-setup/references/csharp/static.md)
- `architect` 明确 DEVTECH 作为技术总览的内容边界。关键机制一节聚焦跨模块流程、核心算法与全局不变量。[架构设计 Skill](skills/architect/SKILL.md)
- 新增仓库的 Serena 项目配置，指定 Python 语言服务器。[Serena 项目配置](.serena/project.yml)

## 0.8.3

- `execute-plan` 明确主 Agent 专职负责流程调度、Plan 状态维护和工作派发。[执行 Skill](skills/execute-plan/SKILL.md)
- 编程开发 workbook 明确文档先行的条件。特定模块的功能修复或补正涉及尚未对齐的设计文档时，先安排修订文档，再安排开发。[编程开发 workbook](skills/workbook/workbooks/programming-development/WORKBOOK.md)

## 0.8.2

- 编程开发 workbook 明确按工作涉及的内容选择 scope，按需加载 principle。[编程开发 workbook](skills/workbook/workbooks/programming-development/WORKBOOK.md)

## 0.8.1

- Agile Plan 模板移除计划级的执行期和审核期 principle 清单，保留 Stub 专用的补充 principle。[Agile 规划指南](skills/to-plan/references/agile/guide.md)
- 编程开发 workbook 将文档先行要求放入 Stub 工序划分说明，并限定为特定模块的功能修复或补正。[编程开发 workbook](skills/workbook/workbooks/programming-development/WORKBOOK.md)

## 0.8.0

- 新增手动调用的 `progress-report`。并行核查设计、工程和 Plan 进度，生成附证据和下一步建议的 HTML 报告。[进度报告 Skill](skills/progress-report/SKILL.md)
- Agile Plan 按完整 ID 列出需特别关注的执行与审核原则。对应阶段规则已要求加载的原则可省略。[Agile 规划指南](skills/to-plan/references/agile/guide.md)
- 编程开发 workbook 要求功能修复先安排技术文档修订，并按具体设计问题与目标语言选择原则 scope。[编程开发 workbook](skills/workbook/workbooks/programming-development/WORKBOOK.md)

## 0.7.0

- `principles` 按场景列出抽象与边界深度、代码库变更策略的候选原则。升级 Skill 和扩展快照前，先将 CLI 升级到 `0.7.0`。[原则 Skill](skills/principles/SKILL.md) · [CLI 更新记录](docs/cli-changelog.md#070)
- `architect` 按设计问题查阅原则。组合原则细化了业务实体采用组合、类型判别和架构基类采用继承的条件。`program-guard-setup` 用独立指引说明代码规模和嵌套检查。[架构设计 Skill](skills/architect/SKILL.md) · [组合原则](skills/principles/principles/programming-design-abstraction/prefer-composition-over-inheritance/PRINCIPLE.md) · [代码规模与嵌套](skills/program-guard-setup/references/code-size-and-nesting.md)
- `execute-plan` 明确子代理可按 Stub 的工作范围补查原则。Flow 规划与审核指引更新了同步失败和 Spec 定位失败的判断方式。[Agile 执行约束](skills/execute-plan/references/agile/dev-constraints.md) · [Flow 规划格式](skills/to-plan/references/flow/format.md) · [Flow 审核](skills/to-plan/references/flow/test-review.md)
- 新增 ARD 与四个 CLI 的 Implementation Spec，记录模块职责、公开契约和关键运行流程。[架构职责](docs/ARD.md) · [CLI 实现设计](DEVTECH.md)

## 0.6.4

- `architect` 在 DEVTECH 中记录架构层的工程载体、引用方向和组合根位置。Implementation Spec 按 DEVTECH 约束依赖接口，并明确领域模型和应用编排的职责。[架构设计 Skill](skills/architect/SKILL.md) · [DEVTECH 模板](skills/workbook/workbooks/project-setup/assets/templates/DEVTECH.md) · [Implementation Spec 模板](skills/architect/references/templates/implementation-spec.temp.md)
- 新增领域不变量原则，将值约束、状态转移和业务规则放入领域模型。依赖方向原则明确内层接口由外层基础设施实现，并在组合根装配。[领域不变量原则](skills/principles/principles/programming-design-architecture/keep-domain-invariants-in-domain-models/PRINCIPLE.md) · [依赖方向原则](skills/principles/principles/programming-design-architecture/point-dependencies-inward-toward-business-decisions/PRINCIPLE.md)
- `program-guard-setup` 依据 DEVTECH 与 ARD 配置 C#、Python 和 TypeScript 项目的架构门禁。架构待定时，先配置语言门禁和通用检查。[编程门禁 Skill](skills/program-guard-setup/SKILL.md)
- 编程开发 workbook 将常规的新模块开发归入单轮交付，将复杂逻辑、应用框架或主循环重构等工作归入分阶段审核。[编程开发 workbook](skills/workbook/workbooks/programming-development/WORKBOOK.md)
- 架构报告输出到 `.tmp/answer-me/arch-report/`。项目 `AGENTS.md` 模板的公共工具速查移除 `plan-toolkit` 条目。[报告指引](skills/architect/references/reports/report-guide.md) · [AGENTS.md 模板](skills/workbook/workbooks/project-setup/assets/templates/AGENTS.md)

## 0.6.3

- Agile 执行和审核约束要求子代理加载 `summary.md` 指定且适用于当前工作的 principle，移除自行检索的说明。审核约束同时明确 `summary.md` 的状态由调度者维护。[执行约束](skills/execute-plan/references/agile/dev-constraints.md) · [审核约束](skills/execute-plan/references/agile/review-constraints.md)
- 编程开发 workbook 的语言规范只指向任务涉及的语言 scope，移除其中的代码规模检查引用。[编程开发 workbook](skills/workbook/workbooks/programming-development/WORKBOOK.md)

## 0.6.2

- 重组跨语言编程原则。`programming-workflow` 和 `programming-code-metrics` 分别接替 `programming` 和 `programming-scale`，状态建模独立为 `programming-design-state`。移除 `programming-pragmatic` scope 和「依赖指向稳定模块」原则。[编程开发 workbook](skills/workbook/workbooks/programming-development/WORKBOOK.md)
- 合并模块划分的重复原则。仅集中实现同一规则的重复分派，并明确引入抽象和校验外部输入的适用条件。[模块职责](skills/principles/principles/programming-design-module/group-module-responsibilities-by-reason-to-change/PRINCIPLE.md) · [分派](skills/principles/principles/programming-design-abstraction/centralize-repeated-dispatch-for-the-same-rule/PRINCIPLE.md)
- 同步 workbook、Skill 和编程门禁指引中的资源 ID，清除旧的点号短键和无效的 scope 引用。自定义 workbook 或脚本如果引用了旧 ID，用 `handbook list --kind principle` 查询新版 ID 后更新引用。[Handbook 指引](src/trigrams_toolkit/resources/handbook/README.md)

## 0.6.1

- `architect` 的 Implementation Spec 用目标语言的精简声明定义核心类型和公开签名，并用文字补充数据所有权、不变量和失败语义。模板新增常驻的生命周期与驱动机制小节，报告指引同步更新。[架构设计 Skill](skills/architect/SKILL.md) · [Implementation Spec 模板](skills/architect/references/templates/implementation-spec.temp.md) · [报告指引](skills/architect/references/reports/implementation-spec-report.md)
- `principle-maintenance` 在起草新原则前核对已有 scope，优先复用匹配的 scope，并检查候选名称是否重名。[原则维护 Skill](skills/principle-maintenance/SKILL.md)
- 编程开发 workbook 明确按任务涉及的语言加载对应 scope 下的 principle。[编程开发 workbook](skills/workbook/workbooks/programming-development/WORKBOOK.md)

## 0.6.0

- 新增 `axiomatic-audit`。显式调用后，审查源码中的显式依赖和隐式变更耦合，并用设计矩阵呈现证据与结论。[审计 Skill](skills/axiomatic-audit/SKILL.md)
- `execute-plan` 统一承担 Agile 和 Flow 的执行入口。原 `execute-task` 与 `delivery-review` 的约束并入 Flow 指南，由调度者派发开发和审核子代理。[执行 Skill](skills/execute-plan/SKILL.md)
- Agile Plan 在 `summary.md` 中展开适用的调度、执行与审核规则。每个 Stub 的交付和审核记录归入对应目录。[Agile 规划指南](skills/to-plan/references/agile/guide.md)
- 新增防止测试反推领域模型的审核原则，补充 C#、Python 和 TypeScript 的类型与分派原则，并同步 `program-guard-setup` 的静态检查映射。[编程门禁 Skill](skills/program-guard-setup/SKILL.md)
- 项目装配以 `agent` 指定宿主，并沿用已有扩展配置。使用新版装配指南前，先升级 CLI 至 `0.6.0`。[CLI 更新记录](docs/cli-changelog.md#060)

## 0.5.4

- 工具包与 CLI 独立发布。工具包用 `vX.Y.Z` 标签，CLI 用 `vcli-X.Y.Z` 标签触发 PyPI 发布。[维护与发布](docs/maintenance.md#ci-与发布)

## 0.5.3

- 明确 `doc-polish` 在编辑技术类或产品类文档前加载语言规范。美术与文本创作保留原有表达。[文档润色 Skill](skills/doc-polish/SKILL.md)

## 0.5.2

- 明确 `architect` 的 Implementation Spec 承载 Module 与 Feature 的详细程序设计。模板集中定义模块边界、公开契约和核心状态，并按模块形态选用运行机制与可靠性章节。[架构设计 Skill](skills/architect/SKILL.md) · [Implementation Spec 模板](skills/architect/references/templates/implementation-spec.temp.md)
- Implementation Spec 的可视化报告将独立功能流和复杂子流程分别成图。[报告指引](skills/architect/references/reports/implementation-spec-report.md)

## 0.5.1

- 明确 `architect` 的可视化汇报交接。主 Agent 提供设计文档、引用和报告指引的路径，子代理独立读取指引并生成 ARD 或 Implementation Spec 的 HTML 报告。[架构设计 Skill](skills/architect/SKILL.md)
- README 增加首份 Plan 的规划与执行示例，并介绍默认 Agile 模式的交付流程和文件结构。[README](README.md)

## 0.5.0

- `to-plan` 改为显式调用。新建 Plan 默认采用 Agile 模式，Flow 模式需显式指定。Agile Plan 在 `summary.md` 定义可独立验收的 Stub，在 `Sxx-result.md` 记录开发交付和审核，在 `review.md` 记录整体验收。[规划指引](skills/to-plan/SKILL.md) · [Agile 调度指引](skills/execute-plan/references/agile/guide.md)
- `plan-toolkit` 仅处理 Flow Plan。带 `plan-type: agile` 的 Plan 返回 `unsupported_plan`，未知的 `plan-type` 返回 `invalid_plan`。未声明 `plan-type` 的既有 Flow Plan 仍可读取。[Plan 协议](src/trigrams_toolkit/resources/plan/PROTOCOL.md)
- Workbook 可按条件将调度、执行和审核规则写入 Agile Plan。编程开发 workbook 按改动规模选择单轮交付或分阶段审核。[Agile 规划指引](skills/to-plan/references/agile/guide.md) · [编程开发 workbook](skills/workbook/workbooks/programming-development/WORKBOOK.md)
- `toolkit-maintenance` 将 `maintenance-knowledge`、`maintenance-skill`、`maintenance-tooling` 和 `maintenance-workbook` 合入 `maintenance-extension`，并将维护原则整理为 6 个 scope。同时移除 `core:workbook:document-production`。升级时，已接入维护扩展的项目可同步扩展快照，并更新项目中指向已移除资源的引用。[维护扩展](extensions/toolkit-maintenance/README.md) · [项目接入](docs/getting-started.md)
- `architect` 要求 ARD 至少定义一个带 `（Arch）` 标记的框架模块。框架模块负责工程底座，业务模块负责领域行为，登记时保留模块原名。[架构设计 Skill](skills/architect/SKILL.md)
- CI 将 4 组平台检查汇总为 `PR checks`。发版 PR 校验源码并验收发行包，发布标签工作流构建并跨平台验收实际上传 PyPI 的发行包。[维护与发布](docs/maintenance.md)

## 0.3.4

- 明确 `architect` 编写 DEVTECH、ARD 或 Implementation Spec 时可参阅 `docs/research/` 中的研究内容。正式文档中仍禁止添加指向这些研究文档的链接。[architect](skills/architect/SKILL.md)

## 0.3.3

- 明确正式设计、计划交付与 `docs/research/` 研究草稿的边界：在 [architect](skills/architect/SKILL.md)、[to-plan](skills/to-plan/SKILL.md)、`execute-task` 与 [project-setup `AGENTS.md` 模板](skills/workbook/workbooks/project-setup/assets/templates/AGENTS.md) 中禁止在正式设计文档、Plan 与 Task 中引用研究草稿，执行阶段统一以正式设计为准。
- 建立 `dev`（日常集成）+ `main`（正式发版）双分支工作流与本地保护钩子（`.githooks/pre-commit`、`.githooks/pre-push`），并在 [参与维护](CONTRIBUTING.md)、[开发与接入](docs/getting-started.md) 与 [维护与发布](docs/maintenance.md) 中补充分支策略、合并方式与 GitHub Rulesets 配置说明。
- 在 [tasks.py](tasks.py) 新增 `bump`（原子对齐 `pyproject.toml`、`toolkit.json` 与各资源清单版本）和 `setup-hooks` 子命令。
- 更新 [ci.yml](.github/workflows/ci.yml) 与 [release.yml](.github/workflows/release.yml)：面向 `main` 的 Release PR 自动执行打包与隔离验收，每日定时巡检跟踪 `origin/dev`，并在发布标签构建前校验其属于 `origin/main` 历史。

## 0.3.2

- 精简 `how`、`why` 与 `effect` 为聚焦取证入口、关键约束、子代理探索与输出要求的紧凑说明，去除通用常识与 Git 检索引导。
- 将 `effect` 设为仅用户显式调用（`disable-model-invocation: true` 与 `skills/effect/agents/openai.yaml`），移除 [decision-maintenance](skills/decision-maintenance/SKILL.md) 与 [principle-maintenance](skills/principle-maintenance/SKILL.md) 对 `effect` 的自动引用，并同步更新 [capabilities.md](skills/toolkit-steward/references/capabilities.md) 说明。
- 简化 [architect](skills/architect/SKILL.md) 的探索引导表述，移除已不再单独维护的 `exploration-experiments.md` 指引，并同步修正 `0.3.1` 记录中的失效路径链接。
- 移除 `.rgignore` 与 `skills/workbook/workbooks/project-setup/assets/templates/.rgignore` 中的注释行。

## 0.3.1

- 从 [skills/architect/SKILL.md](skills/architect/SKILL.md) 抽离架构可视化报告公共约束至 [report-guide.md](skills/architect/references/reports/report-guide.md)，并由 [ARD 报告指引](skills/architect/references/reports/ard-report.md) 与 [Spec 报告指引](skills/architect/references/reports/implementation-spec-report.md) 统一引用。
- 修正 [architect](skills/architect/SKILL.md)、`skills/architect/references/exploration-experiments.md`、[report-guide.md](skills/architect/references/reports/report-guide.md) 与 [programming-development](skills/workbook/workbooks/programming-development/WORKBOOK.md) 中把 principle `scope` 误作单条原则或残留旧聚合表述的写法，明确按 `scope` 筛选与加载原则。
- 明确 [extension-setup-toolkit-maintenance](extensions/toolkit-maintenance/skills/extension-setup-toolkit-maintenance/SKILL.md) 中按工作对象加载的是维护 `workbook`，并将 [Handbook 协议](src/trigrams_toolkit/resources/handbook/PROTOCOL.md) 中的 `programming-design` 示例同步为 `programming-design-architecture`。

## 0.3.0

- 将架构可视化报告的全局外部依赖从 `archify` 替换为 `answer-me-with-html`（`QingYunA/answer-me-with-html`），同步更新 `harness-install` 的全局依赖声明、装配协议、第三方声明及项目接入文档。
- 重构 `architect` 的可视化汇报流程与 [ARD 报告指引](skills/architect/references/reports/ard-report.md)、[Spec 报告指引](skills/architect/references/reports/implementation-spec-report.md)：采用 `tree`、`flow`、`sequence`、`class`、`state`、`api`、`er` 等原生组件展示架构与执行流程，支持 `+`/`-`/`~` 变更对比与 `ask` 审阅决策卡片，并禁止借用源码实现补充设计事实。
- 新增显式触发的工作流 Skill `program-guard-setup`，为 TypeScript/JavaScript、C#/.NET 与 Python 提供按原则映射编译器、Linter 与架构检查的工具链指引，并在 `verify_toolkit.py` 中校验其原则引用。
- 更新 `keep-code-within-scale-limits` 规模检查表述及首页 `README.md` 引导说明。

## 0.2.0

- `handbook`、`plan-toolkit` 与 `project-state` 从当前目录向上查找最近的 `.agents/harness.json`，在项目子目录中也能定位项目资源、Plan 与登记状态。查找范围受 `.git` 和 `.tmp` 边界限制。扩展装配命令 `harness-install` 以当前目录为准。
- 统一上述三个 CLI 的项目内相对路径解析规则，并补充项目根发现、边界与子目录调用的回归测试。
- 按 `project-setup` 基线整理仓库的 `AGENTS.md`，预留 Plan 与复盘目录。
- 更新 GitHub 首页，加入水墨横幅、快速接入说明与 core Skill 导航。项目展示名称统一为 Trigrams toolkit。

## 0.1.1

- 新增 `.github/workflows/release.yml` 与 `python tasks.py check-release`，在推送 `v*` 标签后通过 PyPI Trusted Publishing（OIDC）自动执行版本核对、构建、跨平台验收并发布发行包；完善 `pyproject.toml` `[project.urls]` 与 `docs/pypi-readme.md` 公开链接。
- 将 `core:workbook:initialize` 重构为 `core:workbook:project-setup`，按“基础配置与资源核对 → 目录骨架搭建 → 项目级核心文档维护”三大核心底座、可选扩展管理（工作 4）与显式触发的存量迁移清单（工作 5）分层；从 `toolkit-steward` 抽离扩展管理，统一按路径读取扩展 setup。
- 将 `extension-setup-game` 与 `extension-setup-toolkit-maintenance` 规范为四段正交结构，并关闭模型自动调用（`disable-model-invocation: true` 与 `agents/openai.yaml`）。
- 同步更新 `plan-toolkit`、`project-state` 重建提示语及协议文档中的 `project-setup` 引用；新增根 [README.md](README.md)，并在公开文档中补全正式 GitHub／PyPI 来源与精简安装命令。

## 0.1.0

- 统一发布 Python CLI 包 `trigrams-toolkit`，提供 `plan-toolkit`、`project-state`、`handbook` 与 `harness-install` 四个标准入口，并随包交付协议 schema、核心类型与宿主 adapter 模板。
- 四个 CLI 的帮助（`-h`／`--help`）与版本（`-v`／`--version`）可在任意目录查询；业务命令均在目标项目根目录执行。
- `plan-toolkit` 通过 `inspect`、`mark`、`block`、`cancel` 查询和维护计划与任务状态，Task 目录保存工作要求与交付证据。
- `project-state` 将 Module、Feature、Artifact 身份与额外关系保存在项目根的 `.project-state/state.json`，提供公共实体视图查询：`locate` 返回单实体，`related` 返回一跳 `items` 与 `relations`，`list` 返回基础视图。
- `handbook` 按正文头发现并加载全局 core、项目扩展快照与项目自建的 workbook 与 principle，支持多 ID 批量加载、`validate` 校验与 `import-principle` 原则入库。
- `harness-install` 预览并装配项目扩展快照（`.agents/extensions/<extension>/`）与宿主 adapter，保存 SHA-256 基线并在首次装配、增补或同步时补齐全局 `archify` 与 `smell-check`；提供 `archive PATH...` 归档明确的项目内相对路径。
- core Skill（`skills/`）与领域扩展（`extensions/game/`、`extensions/toolkit-maintenance/`）通过 Vercel skills 分发；`core:workbook:initialize` 随模板提供 `.gitignore`、`.ignore`、`.rgignore` 与基础项目文档结构。
- 支持 Windows 与 Linux 本机路径，并提供面向 PR 与发布候选的跨平台 CI 校验与隔离包验收流程。
