# ARD

依据 `DEVTECH` 已确立的 `Architecture Layer` 清单，按下方格式规划并展示 `Module → Feature` 结构。若 `DEVTECH` 未定义 `Architecture Layer` 或现有分层无法覆盖本次变更，应先停工并通知用户在 `DEVTECH` 中确立或修订架构层。Module 与 Feature 名称使用 `kebab-case` 格式，职责简述使用用户语言；Feature 按行为职责正交划分。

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

## 原则与交付收尾

- **原则**：规划或调整架构结构时，使用 `principles` skill 按需读取 `programming-design-architecture`、`programming-design-module` scope 下的原则。
- **影响面清理**：变更既有 Module / Feature 边界或归属时，同步核查并清理受影响的 Implementation Spec。
- **身份登记**：获授权交付且涉及新建 ARD、新建/改名 Module 或 Feature、调整归属时，读取[身份登记与回写](registry.md)登记并回填 ID。
- **可视化汇报**：新建或修订完成后，读取[架构可视化汇报派发](reports/dispatch.md)，派发独立 subagent 生成 ARD 单页报告。
