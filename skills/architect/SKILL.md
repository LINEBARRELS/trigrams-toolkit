---
name: architect
description: 探索技术设计，或维护 DEVTECH、ARD 与代码实现 Spec。用于宏观架构、Module / Feature 边界、公共契约和技术设计变更。
metadata:
  harness-toolkit-type: workflow
---

# architect

## 设计与文档

各种文档的保存路径默认使用 `DEVTECH.md`、`docs/ARD.md`、`docs/implementation-specs/` 和 `docs/research/`。

正式文档记录已确定的架构设计；未定方案与设计研讨归入研究目录。

先阅读与本次工作相关的设计文档，结合用户目标和项目现状，明确本次的设计工作内容。再使用 `principles` skill 获取 `programming-design-architecture` scope 下适用于本次设计的原则。
涉及下列设计问题时，按需补查额外的原则。

| 设计问题 | scope |
| --- | --- |
| 选择抽象方式，判断是否需要接口或扩展点 | `programming-design-abstraction` |
| 确定状态归属、不变量或派生关系 | `programming-design-state` |
| 划分模块职责，确定公开接口与依赖边界 | `programming-design-module` |
| 组织目录、源文件与模块入口 | `programming-design-repo` |
| 声明类型、属性、常量或公共签名 | 目标编程语言的 scope |

- **非正式的设计探索**：仅做前期调研、需求展开或方案比选、不维护下方三种正式文档时，读取[非正式设计探索规范](references/design-exploration.md)。
- **DEVTECH**：项目的正式技术入口总览，维护前读取[DEVTECH 编写规范](references/devtech.md)。
- **ARD**：依据 DEVTECH 的 `Architecture Layer` 规划 `Module → Feature` 结构，维护前读取[ARD 编写规范](references/ard.md)。
- **Implementation Spec**：单 Module 及其 Feature 的实现契约与源码摘要索引，维护前读取[Implementation Spec 编写规范](references/implementation-spec.md)。

技术术语按适用范围单点维护：模块内术语写入对应 Implementation Spec，跨模块共享时上浮至 DEVTECH 并移除局部重复定义，跨顶层概念同步至 AGENTS.md。直接引用上游规则与术语，不维护多处副本。

变更已有的正式设计时，应充分考虑受影响的 Spec、公共契约，及时对过时的设计内容进行清理。

## 身份登记与回写

仅在获授权的正式交付时，依次登记本次工作涉及的新建正式文件与架构实体。

1. **Module**：新建时运行 `project-state register module "<Module 名称>"`，将返回的实体 ID 回填至 ARD 对应节点。已有 Module 改名时带 `--id <已有 Module ID>` 保持身份。
2. **Feature**：新建时运行 `project-state register feature "<Feature 名称>" --module <Module ID>`，将返回的实体 ID 回填至 ARD 对应节点。已有 Feature 改名或调整归属时传入原 `--id` 与目标 `--module`。
3. **Implementation Spec**：运行 `project-state register artifact <Spec 路径> --kind core:architecture-spec --module <Module ID>`，以重复的 `--feature <Feature ID>` 提交本 Spec 覆盖的 Feature 列表。工具自动分配并维护文稿头中的身份与归属，将类型保存在索引。

登记 DEVTECH 或 ARD 时，运行 `project-state register artifact <文稿路径> --kind core:code-architecture`。

更新 Spec 时沿用已有身份。登记成功后再回填 ID 或继续使用该身份。写入结果不确定时，先按下表核对，避免直接读取 `.project-state` 或全量 `list`。同名节点需核对 ID 和归属。

| 需要确认 | 命令 |
| --- | --- |
| 登记数量 | `project-state summary` |
| ARD、DEVTECH 或 Spec 是否登记 | `project-state find --path <文稿路径>` |
| 已知 ID 是否登记 | `project-state find --id <ID>` |
| 模块或其下的功能 | `project-state find --kind module "<名称>"` 或 `project-state find --kind feature --module <Module ID>` |
| 某个 Feature 的 Spec | `project-state find --kind core:architecture-spec --feature <Feature ID>` |

`find` 默认返回 5 条。有更多结果时优先加条件缩小范围。需要正文路径时用 `locate <ID>`，需要一跳关系时用 `related <ID>`。参数见 `project-state <子命令> --help`。

## 架构可视化汇报

新建或修订 ARD 或 Implementation Spec 后，派发不继承当前会话上下文的独立 subagent 生成供用户审阅的可视化报告。ARD 单独成页，Implementation Spec 按 Module 单独成页。

1. **派发**：向 subagent 提供维护后的文档、必要引用（修订时可附文档差异供标注变更）及汇报规则文件路径：
   - 通用规则：[报告通用指引](references/reports/report-guide.md)
   - 专项规则：ARD 使用[ARD 报告指引](references/reports/ard-report.md)，Implementation Spec 使用[Spec 报告指引](references/reports/implementation-spec-report.md)
2. **交付**：subagent 按指引生成单页 HTML，返回成品路径与核对摘要。主 Agent 在回复中直接附上链接，交由用户审阅。

可视化汇报的规则交由 subagent 独立读取执行，主 Agent 仅负责派发与接收成品，不额外介入汇报细节。

## 工作边界

- 探索类任务的结论与产出保留在 `docs/research/`，不自动升级为正式文档，不登记架构身份。
- 编写正式 DEVTECH、ARD 或 Implementation Spec 时可参阅 `docs/research/` 中的 `deep-dive` 类深入调研作为输入，但正式文档不应链接引用研究草稿，以保持正式定稿与设计探索的清晰边界。
