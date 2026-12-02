---
name: architect
description: 探索技术设计，或维护 DEVTECH、ARD 与代码实现 Spec。用于宏观架构、Module / Feature 边界、公共契约和技术设计变更。
metadata:
  harness-toolkit-type: workflow
---

# architect

## 设计与文档

各种文档的保存路径默认使用 `DEVTECH.md`、`docs/ARD.md`、`docs/implementation-specs/` 和 `docs/research/`。

正式文档记录已确定的架构设计；未定方案与设计研讨归入研究目录。动笔编辑文档前使用 `doc-polish`。

先阅读与本次工作相关的设计文档，结合用户目标和项目现状，明确本次的设计工作内容。再使用 `principles` skill 获取 `programming-design-architecture` scope 下适用于本次设计的原则。
涉及下列设计问题时，按需补查额外的原则。

| 设计问题 | scope |
| --- | --- |
| 选择抽象方式，判断是否需要接口或扩展点 | `programming-design-abstraction` |
| 确定状态归属、不变量或派生关系 | `programming-design-state` |
| 划分模块职责，确定公开接口与依赖边界 | `programming-design-module` |
| 组织目录、源文件与模块入口 | `programming-design-repo` |
| 声明类型、属性、常量或公共签名 | 目标编程语言的 scope |

- **非正式的设计探索**：仅做前期调研或方案比选、不维护下方三种正式文档时，基于项目现状与设计目标比较候选方案，记录研究结论与待裁决问题，按主题保存至 `docs/research/` 下的可复用专题子文件夹。
- **DEVTECH**：定位为项目的**正式技术入口总览**，让读者在不翻阅全部设计的前提下快速建立全局技术心智模型。内容限定为工程简介、技术栈与外部依赖、应用架构（`Architecture Layer`）、关键功能与核心算法机制、跨模块通用术语四部分，按以下边界编写：
  - **技术栈与外部依赖**：说明核心编程语言/运行时/版本、关键框架、重要插件与类库、决定系统形态的外部依赖及交付与运行方式。
  - **应用架构**：结合项目技术栈和应用形态切分实际所需的架构层，辨析各层包含的职责成分（核心领域、应用编排、入口适配、基础设施实现、公共原语及组合根），据此判定层间的引用关系与调用方向：核心领域不依赖基础设施，基础设施反向实现内层声明的接口，并由组合根集中装配。列明各 `Architecture Layer` 对应的代码工程载体、整体职责、引用关系及运行环境约束。
  - **关键功能与核心算法机制**：仅提炼**跨模块主干机制**或**决定项目核心技术形态的算法与策略**（如核心数据与控制流、关键算法选型与基本思想、全局一致性/并发/持久化不变量）。每项机制以精炼段落或短要点讲清“解决什么问题、采用什么机制、守住什么不变量”，不展开逐步执行过程。
  
禁止在 DEVTECH 堆叠、细化单模块内部的数据结构字段、公开签名、库级配置开关、状态转移细节、异常分支、伪代码与算法细则，以及逐用例或工具名罗列与入参裁剪规则。

- **ARD**：依据 `DEVTECH` 已确立的 `Architecture Layer` 清单，按下方格式规划并展示 `Module → Feature` 结构。若 `DEVTECH` 未定义 `Architecture Layer` 或现有分层无法覆盖本次变更，应先停工并通知用户在 `DEVTECH` 中确立或修订架构层。Module 与 Feature 名称使用 `kebab-case` 格式，职责简述使用用户语言；Feature 按行为职责正交划分。
  - **框架模块（`Arch`）**：定义承载工程底座的框架模块，作为代码落地的第一步。框架模块及其 Feature 规定工程的物理与运行形态（如包与工程管理、主循环与启动器、容器与依赖装配、层内公共底座契约），并决定各层业务模块的承载方式（如类、包、子工程或链接库）。全项目至少设置一个框架模块，其 Feature 仅列框架搭建关键点，不包含具体业务功能。
  - **Spec 检索**：ARD 不列举模块对应的 Spec；运行 `project-state related <Module ID>`，从 `data.items` 读取 Artifact 的 `path`。从 Feature 查找所属模块资料时，先取 `locate <Feature ID>` 的 `data.moduleId` 或 `related <Feature ID>` 返回的 Module，再查询该 Module。

ARD 节点格式如下；按实际结构重复 Module 与 Feature。框架模块在模块名后紧接 `（Arch）` 标注（登记 `project-state` 时传入的模块名称不含 `（Arch）`）；已登记节点填写真实 ID，尚未登记时省略 ID 括号，登记成功后回填。

```markdown
## <架构层名称>

### <arch-module-name>（Arch）（<真实 Module ID>）

<框架模块职责简述>

- **<feature-name>（<真实 Feature ID>）**：<框架搭建关键点简述>

### <module-name>（<真实 Module ID>）

<业务模块职责简述>

- **<feature-name>（<真实 Feature ID>）**：<Feature 职责简述>
- **<feature-name>（<真实 Feature ID>）**：<Feature 职责简述>
```

- **Implementation Spec**：每个 Module 的实现设计集中在一份 Spec，承载 ARD 中该 Module 及其 Feature 的详细程序设计，按[模板](references/templates/implementation-spec.temp.md)编写常驻章节并按需启用可选章节。文档仅约束影响跨模块协作、状态不变量与运行正确性的设计决策，不为填满模板虚构章节，编写时遵循以下准则：
  - **单模块由边界向内推导**：在单个 Module 内部，先从所属架构层定位与调用场景出发，界定外部依赖与数据、资源所有权。随后提炼领域模型、权威状态与不变量，锁定对外签名与失败语义，最后展开内部生命周期与驱动机制。
  - **代码声明定契约**：依赖接口、关键常量、枚举、领域与持久化结构、公开签名及错误类型，应以项目目标语言写成无函数体的精简声明（跨进程协议可用 IDL 或路由契约）。演进既有模块时沿用工程真实符号。不直接对外暴露的内部状态，仅在承载核心状态机、并发边界或持久化格式时声明骨架。函数体控制流与私有辅助结构留给编码阶段实现。
  - **文字仅补动态语义**：代码声明锁定命名、类型、可空性、可变性与调用签名。自然语言只补充代码未能表达的所有权归属、合法值域、状态不变量、前置后置条件及失败影响。代码已声明的字段与参数不再用文字重复罗列。


技术术语按适用范围单点维护：模块内术语写入对应 Implementation Spec，跨模块共享时上浮至 DEVTECH 并移除局部重复定义，跨顶层概念同步至 AGENTS.md。直接引用上游规则与术语，不维护多处副本。

开发中遇到设计问题时，确认事实与既有授权，交付文档路径、设计结论与待裁决问题；变更已有正式设计时，列明受影响的 Spec、公共契约、消费者及重新验证范围。

围绕多个模块构思 Implementation Spec 时：
  - 遵循“被依赖方先行”：优先定稿无外部依赖的核心领域模块与各层 `Arch` 框架模块，再按依赖关系依次展开其余模块。
  - 可基于模块在架构中的职责进行分组，分析哪些模块的 Spec 适合成组一起编写。
  - 各 Spec 直接引用上游已定契约；对本模块声明的接口或扩展点只定契约语义，不越界预设下游实现。
  - 先将 Spec 的分组、编写顺序告知用户，等待用户确认，切勿随意地批量修改 Spec。

## 身份登记与回写

仅在获授权的正式交付时，依次登记本次工作涉及的正式文件与架构实体。

1. **Module**：新建时运行 `project-state register module "<Module 名称>"`，将返回的实体 ID 回填至 ARD 对应节点。已有 Module 改名时带 `--id <已有 Module ID>` 保持身份。
2. **Feature**：新建时运行 `project-state register feature "<Feature 名称>" --module <Module ID>`，将返回的实体 ID 回填至 ARD 对应节点。已有 Feature 改名或调整归属时传入原 `--id` 与目标 `--module`。
3. **Implementation Spec**：运行 `project-state register artifact <Spec 路径> --kind core:architecture-spec --module <Module ID>`，以重复的 `--feature <Feature ID>` 提交本 Spec 覆盖的 Feature 列表。工具自动分配并维护文稿头中的身份与归属，将类型保存在索引。

登记 DEVTECH 或 ARD 时，运行 `project-state register artifact <文稿路径> --kind core:code-architecture`。

更新 Spec 时沿用已有身份。登记成功后再回填 ID 或继续使用该身份。写入结果不确定时先通过 `project-state list`、`locate` 或 `related` 核对既有节点。具体参数与选项参考 `project-state <子命令> --help`。

## 架构可视化汇报

新建或修订 ARD 或 Implementation Spec 后，派发不继承当前会话上下文的独立 subagent 生成供用户审阅的可视化报告。ARD 单独成页，Implementation Spec 按 Module 单独成页。

1. **派发**：向 subagent 提供维护后的文档、必要引用（修订时可附文档差异供标注变更）及汇报规则文件路径：
   - 通用规则：[报告通用指引](references/report-guide.md)
   - 专项规则：ARD 使用[ARD 报告指引](references/ard-report.md)，Implementation Spec 使用[Spec 报告指引](references/implementation-spec-report.md)
2. **交付**：subagent 按指引生成单页 HTML，返回成品路径与核对摘要。主 Agent 在回复中直接附上链接，交由用户审阅。

可视化汇报的规则交由 subagent 独立读取执行，主 Agent 仅负责派发与接收成品，不额外介入汇报细节。

## 工作边界

- 探索类任务的结论与产出保留在 `docs/research/`，不自动升级为正式文档，不登记架构身份。
- 编写正式 DEVTECH、ARD 或 Implementation Spec 时可参阅 `docs/research/` 中的研究内容作为输入，但正式文档不应链接引用研究草稿，以保持正式定稿与设计探索的清晰边界。
