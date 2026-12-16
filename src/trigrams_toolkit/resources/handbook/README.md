# Handbook

handbook 提供 workbook、principle 与 judgement 的发现、加载和校验，并将已审定原则草稿写入项目正式库。完整契约见 [PROTOCOL.md](PROTOCOL.md)。

| 命令 | 返回与用途 |
| --- | --- |
| `scopes [--kind workbook\|principle\|judgement]` | 列出当前可见 scope，去重、排序。judgement 的分类取自引用它的原则 |
| `list [--kind workbook\|principle\|judgement] [--scope SCOPE [SCOPE ...]]` | 返回候选的 ID 与描述。原则菜单在 `judgements[]` 中展开问题、场景与跨 scope 的候选。单独查询 judgement 可取得定义 ID |
| `load ID [ID ...]` | 返回 `resources` 数组，每项只含 `resourceId` 和 `content`。workbook 递归加载依赖，每份资料只返回一次 |
| `locate ID` | 按完整 ID 或唯一短名返回 `resourceId` 和绝对路径 `entryPath`，用于读取入口及相对附件 |
| `validate` | 校验布局、头信息、身份、judgement 分支引用及 workbook 的 `includes` |
| `import-principle FILE --scope SCOPE --name NAME [--replace]` | 写入已审定草稿，返回 resourceId、绝对 entryPath 和 operation（created 或 updated） |

```powershell
handbook scopes --kind principle
handbook list --kind judgement
handbook load core:judgement:codebase-change-strategy
handbook locate core:workbook:project-setup
handbook list --kind principle --scope programming-design-architecture programming-workflow
handbook load core:principle:programming-design-architecture/separate-business-decisions-from-external-details
handbook validate
```

principle 使用 `principles/<scope>/<principle>/PRINCIPLE.md`。一级目录完整名称是 scope，二级英文小写连字符目录是原则名称。例如 `programming-design-architecture` 与 `programming-workflow` 是两个平级 scope，筛选精确匹配。ID 派生为 `<source>:principle:<scope>/<principle>`；唯一时可用 `scope/principle` 短名。

```yaml
---
description: 划分表现渲染、外部交互、编排逻辑与业务数据决策职责边界时使用。
---
```

常规 principle 只需 `description`。条件原则可在 `judgementBranches` 中声明 `{judgement, branchId}` 引用。问句与场景统一维护在核心资料库的 `judgements/<name>/JUDGEMENT.md`。菜单中的任一 `when` 适用于当前对象时，按同支候选的 `description` 选读正文。单条加载原则或 judgement 只返回该入口。

workbook 沿用 `<scope>` 或 `<scope>-<topic>` 目录；scope 取第一个连字符前的部分。其 YAML 头保留 name、description、可选 resourceId 与 includes，省略 ID 时由来源、workbook 和目录名派生。目录改名时保留已被引用的显式 ID。workbook 的 includes 可跨 scope 引用三种资料。

业务命令从目标项目根运行，输出 JSON。批量加载失败时不返回部分正文。短名歧义返回可直接重试的完整候选 ID。可在任意目录用 `-h` 或 `--help` 查询参数，用 `-v` 或 `--version` 查看工具包版本。

资料来自核心资料库、已登记的项目扩展快照与 `docs/resources.json`。发行包内置 core，源码或可编辑安装直接读取源码树。工具包自身作为目标项目时优先读取该工作树的正式知识库。`--agent` 保留宿主选择，省略时取安装记录或默认 `codex`。Skill 的安装位置不影响 core 查询。资源清单、来源边界和安装说明见协议的“资源清单与安装”。

原则入库前，先审定草稿正文、scope 和 name。项目原则草稿由 `principle-maintenance` 管理；CLI 接受任意位置及文件名。草稿采用上面的 description 头，正文为非空 UTF-8 文本；引用和附件按正式位置安排。CLI 保留原始字节与源草稿，不保存审批状态。

```powershell
handbook import-principle docs/research/principle-drafts/design/use-evidence.md --scope design --name use-evidence
handbook load project:principle:design/use-evidence
```

命令将正文写入当前项目根下的 `docs/knowledge/principles/design/use-evidence/PRINCIPLE.md`。普通项目自动创建或补充 `docs/resources.json`，保留已有有效字段和资源根。工具包源码仓库使用已声明的 core 身份入库，不创建或改写声明。`FILE` 的相对路径从项目根解析，也可传入已审定草稿的绝对路径。默认同名冲突返回错误，审定修订稿后以 `--replace` 更新已有目标。替换缺失目标和源目标相同也返回错误。

预检在写入前核对草稿分支引用和正式身份。引用无效时保留原声明与正文。若发布期间或写后发现失败，`error.current` 给出声明与正文的实际写入状态。恢复时先核对文件，再决定重试方式。
