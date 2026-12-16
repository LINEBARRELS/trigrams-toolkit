---
artifact-id: artifact_qdOijFyOkE
moduleId: module_Pt5qVN2BUA
featureIds:
- feature_rQAo5JcTnZ
- feature_wbruouB6JZ
- feature_rhl5IHnVD4
- feature_AdWOtucY6H
---
# handbook Implementation Spec

## 模块定位与边界

`handbook` 是 CLI 工具层的资料入口，供 Agent 查找、加载和校验 workbook、principle 与 judgement，并将已审定的原则草稿发布到当前项目。每份 judgement 提出一个判断问题，按可观察的场景组织候选原则。Agent 根据任务事实筛选候选，加载 principle 正文取得判断标准和例外。项目根约定见 [DEVTECH](../../DEVTECH.md)。

## 核心契约与代码声明

### 资料来源与身份

目录由一个 core 来源、已登记的[扩展快照](harness-install.md#核心契约与代码声明)和项目 `docs/resources.json` 声明的资源根组成。宿主发现 Skill。Skill 的安装位置和版本不参与 core 解析。

| 资料 | 入口与完整 ID | 归属 |
| --- | --- | --- |
| workbook | 资源根下的 `<目录名>/WORKBOOK.md`。沿用头部声明的 `resourceId`，省略时派生为 `<source>:workbook:<目录名>` | core、扩展或项目维护工作方法，可通过 `includes` 声明显式依赖 |
| principle | `principles/<scope>/<name>/PRINCIPLE.md`，ID 为 `<source>:principle:<scope>/<name>` | core、扩展或项目维护原则正文及其分支引用 |
| judgement | `judgements/<name>/JUDGEMENT.md`，ID 为 `core:judgement:<name>` | core 集中维护问题和分支。每个问题一份文档，供不同来源、不同 scope 的原则引用 |

工具包通过 [toolkit.json](../../toolkit.json) 的 `core.manifest` 声明 `docs/knowledge/resources.json`。清单以 `core` 为来源，资源根为 `principles`、`judgements`、`workbooks`。构建将清单与三棵目录按原字节和相对路径收进 `trigrams_toolkit/resources/handbook/core/`。收集范围包括参考资料和隐藏模板。sdist 应包含重建所需的输入。构建不收集研究草稿、项目自建资料或扩展快照。

读取按下列顺序选择一个 core 来源。

1. 目标是工具包源码仓库时，读取该仓库的正式知识库。以 `toolkit.json` 的工具包身份、`core.tools` 对应的源码树和 `core.manifest` 声明确认这一边界。仅有同名文件、目录或项目资源声明的普通项目不能替换 core。
2. 在其他项目运行源码或可编辑安装的 CLI 时，从 CLI 自身的源码树读取正式知识库。安装发行包时读取包内 core。全局或项目 Skill 内的兼容材料不参与发现。

已声明的 core 清单缺失、损坏、归属错误或路径越界时，报告错误并拒绝入库。不得改用其他副本或改写为 `project`。普通项目继续使用 `docs/resources.json`。独立的 core 资料清单不改变 `project-state` 对 `docs/resources.json` 与根目录 `resources.json` 的读取，也不声明第二份 core 类型。

### judgement 与 principle 的作者格式

以下是 `judgements/codebase-change-strategy/JUDGEMENT.md` 的 YAML 头。目录名提供 judgement 身份。头部字段为 `question` 和 `branches`。每个分支只声明 `branchId` 和 `when`。

```yaml
---
question: （对涉及的每处边界分别判断；如在存量仓库新增模块时，宿主目录布局与新模块内部边界分开判断）本次交付是在既有边界内完成功能，还是负责定义或调整这处边界？
branches:
  - branchId: preserve-boundary
    when:
      - 此处的对外契约和目录布局已经确定，本次交付是在其内修复行为、增加功能或放入新的内部模块。
  - branchId: design-boundary
    when:
      - 目标范围尚无既定边界，本次交付负责确定该范围内的职责、公开契约或目录布局。
      - 任务明确授权调整这处既有边界，边界变更本身属于交付内容。
---
```

`question` 指定一次判断的对象。每一项 `when` 是足以选用该分支的完整情形，同一分支中任一项成立即可。需要同时满足的前提写在同一项里。互斥性针对同一对象的同一次判断。例如，在存量仓库新增退款模块时，宿主目录沿用既有边界而模块内部边界可重新设计，两者分别判断。

principle 头部必填非空字符串 `description`。需要按场景筛选时，增加 `judgementBranches`。下面的原则引用上例中的既有边界分支。

```yaml
---
description: 修改既有代码、控制改动波及面与保持最小完整差异时使用。
judgementBranches:
  - judgement: codebase-change-strategy
    branchId: preserve-boundary
---
```

`judgement` 取判断文档的目录名，`branchId` 在该 judgement 内唯一。目录以这对标识关联原则与分支。一条原则可引用多个分支，多条原则也可引用同一分支。修改问句、场景措辞或标点保留原关联。常规原则只写 `description`。

### 目录接口与命令

```python
# trigrams_toolkit.handbook.guides
@dataclass(frozen=True)
class Guide:
    resource_id: str
    kind: str
    path: Path
    source: Path
    header: dict

class GuideCatalog:
    @classmethod
    def discover(cls, roots: Sequence[Path | ProviderPackage], project: Path,
                 schemas: SchemaCatalog) -> GuideCatalog: ...
    def resolve(self, identity: str) -> Guide: ...
    def scopes(self, kind: str | None = None) -> dict: ...
    def list(self, kind: str | None = None, scopes: Sequence[str] = ()) -> dict: ...
    def load(self, identities: str | Sequence[str]) -> dict: ...
    def locate(self, identity: str) -> dict[str, str]: ...
    def validate(self) -> dict: ...

# trigrams_toolkit.handbook.core
def core_package(project: Path, schemas: SchemaCatalog) -> ProviderPackage: ...
def toolkit_core_declaration(project: Path, schemas: SchemaCatalog) -> ProjectResourceDeclaration | None: ...

# trigrams_toolkit.handbook.location
def installed_extensions(project: Path, record: dict | None, schemas: SchemaCatalog,
                         *, guides: bool = True) -> list[ProviderPackage]: ...
```

`core_package` 为目录查询和装配预览选取一个只读来源。`toolkit_core_declaration` 只核对目标工作树的归属，普通项目返回 `None`。已声明的来源无效时，两者均抛出 `ProtocolError`。

`installed_extensions` 按记录核对扩展声明的身份与版本。调用方可用 `guides=False` 请求只含扩展声明的包。

```text
handbook scopes [--kind KIND]
handbook list [--kind KIND] [--scope SCOPE [SCOPE ...]]
handbook load ID [ID ...]
handbook locate ID
handbook validate
handbook import-principle FILE --scope SCOPE --name NAME [--replace]
```

`KIND` 取 `workbook`、`principle` 或 `judgement`。各命令保留 `--agent` 及其校验，默认沿用项目安装记录或 `codex`。宿主选择不改变 core 来源。CLI 帮助、[命令声明](../../src/trigrams_toolkit/resources/handbook/commands.json)与[资料 Schema](../../src/trigrams_toolkit/resources/handbook/guides.schema.json)应与本契约一致。

## 运行机制与关键设计

### 目录装配与查询（resource-discovery）

`locate` 按 `load` 的完整 ID 和唯一短名规则定位单个入口。返回完整 `resourceId` 和绝对 `entryPath`。命令只读，不展开依赖。进程退出后调用方仍可从入口目录读取相对附件。歧义和未命中沿用 `load` 的错误语义。

每次读命令按项目和目标 agent 装配一次目录。`scopes` 与 `list` 仅读取入口位置和 YAML 头。principle 的 scope 取一级目录全名。workbook 的 scope 取入口目录名中首个连字符之前的部分，没有连字符时取完整目录名。judgement 的可查询 scope 来自引用它的可见原则，单个 judgement 可对应多个 scope。`scopes` 按所选类型返回去重、排序后的 scope。每次 `--scope` 接受一个或多个精确名称，重复传入时取并集。

| 查询 | 返回内容 |
| --- | --- |
| `list --kind principle` | `resources[]` 列出命中 scope 的常规原则。命中分支引用时，另附 `judgements[]` 展开对应的问题、场景与候选原则 |
| `list --kind judgement` | `resources[]` 逐项给出 judgement 的 `resourceId` 和 `description`，其中 `description` 取自 `question`。指定 scope 时列出该范围内原则引用的 judgement。省略 scope 时列出全部定义，包括尚无可见原则引用的定义 |
| `list --kind workbook` | `resources[]` 列出命中 scope 的 workbook，每项包含 `resourceId` 和 `description` |
| `list` 省略 `--kind` | 合并 workbook 清单与原则菜单。judgement 作为独立资源的清单使用 `--kind judgement` 查询 |

原则菜单先按 scope 筛出原则，再收集这些原则直接引用的 judgement。对每个命中的 judgement，目录从全部可见来源和 scope 补齐各分支的候选原则。组装菜单时遇到未定义的 judgement 或分支，整次查询返回 `invalid_reference`。顶层和分支内的 `resources[]` 各自按完整资源 ID 去重、升序排列。跨分支的同一原则在各自分支保留。问题按完整 judgement ID 升序排列，分支和场景保留定义顺序。

菜单只展示有可见候选的分支。只有一个分支有候选时仍展示它的 `when[]`。没有命中任何问题时省略 `judgements`。`resources` 始终为数组，每个候选只含 `resourceId` 和 `description`。以下示例查询 `--kind principle --scope programming-workflow` 时，结果会跨 scope 补齐另一分支的候选。

```json
{
  "resources": [
    {
      "resourceId": "core:principle:programming-workflow/define-contracts-before-implementation",
      "description": "实现或修改模块行为时，先核对既有契约，并明确本次需要新增或变更的契约。"
    }
  ],
  "judgements": [{
    "question": "（对涉及的每处边界分别判断；如在存量仓库新增模块时，宿主目录布局与新模块内部边界分开判断）本次交付是在既有边界内完成功能，还是负责定义或调整这处边界？",
    "branches": [
      {
        "when": ["此处的对外契约和目录布局已经确定，本次交付是在其内修复行为、增加功能或放入新的内部模块。"],
        "resources": [{
          "resourceId": "core:principle:programming-workflow/confine-edits-to-the-smallest-complete-change",
          "description": "修改既有代码、控制改动波及面与保持最小完整差异时使用。"
        }]
      },
      {
        "when": ["目标范围尚无既定边界，本次交付负责确定该范围内的职责、公开契约或目录布局。", "任务明确授权调整这处既有边界，边界变更本身属于交付内容。"],
        "resources": [{
          "resourceId": "core:principle:programming-design-repo/organize-directories-by-business-capability",
          "description": "组织顶层目录结构与特性子目录划分时使用。"
        }]
      }
    ]
  }]
}
```

菜单中的每个问题只含 `question` 和 `branches`，每个分支只含 `when` 和 `resources`。Agent 按任务事实判断场景，再按 `description` 选读同支中的一条或多条原则。事实不足以区分互斥分支时，Agent 指出待澄清的条件。

### 正文加载（resource-loading）

`load` 精确匹配完整 ID，短名应在当前目录唯一。principle 短名为 `<scope>/<name>`，judgement 短名为 `<name>`。例如，`handbook load core:judgement:codebase-change-strategy` 只返回该 judgement 文档。直接加载 principle 也只返回该原则。分支引用用于发现候选，只有 workbook 的显式 `includes` 会展开依赖。

单条与批量加载使用同一成功结构 `{"resources":[{"resourceId":"…","content":"…"}]}`。`resourceId` 是完整 ID，`content` 是含 YAML 头的 Markdown 全文。批量加载共用一个目录，按输入顺序遍历入口。workbook 可显式引用 workbook、principle 或 judgement。依赖先于引用者返回，每个完整 ID 只出现一次。任一入口或依赖无效时整批失败。短名歧义返回 `resource_conflict`，并在 `error.conflicts` 中列出候选完整 ID。

### 目录校验（resource-validation）

`validate` 检查全部可见资料。成功返回 `checkedSources` 与完整的 `resourceIds`。源码验收与 `harness-install` 的装配预览复用同一套身份和引用规则。

| 校验对象 | 规则与失败语义 |
| --- | --- |
| 入口与头部 | 入口布局应符合所属类型。YAML 头按类型限制字段，先清理字符串首尾空白再校验。principle 的 scope 和目录名、judgement 的目录名及 `branchId` 使用英文小写连字符 token。结构、字段或值域不符返回 `invalid_schema` |
| judgement | `question` 为非空字符串，`branches` 为非空数组。`branchId` 在该 judgement 内唯一。`when` 是非空数组，每项为非空字符串。同一 judgement 内的分支 ID 重复或同一分支内的场景文字重复，返回 `invalid_schema` |
| principle | `judgementBranches` 可省略。声明时须为非空数组，每项只含 `judgement` 和 `branchId`，同一对引用在一条原则中唯一。判断文档的目录名或分支不存在时返回 `invalid_reference`，错误指明原则 ID 与引用的标识对 |
| 目录与依赖 | 一个完整 ID 对应一个物理入口，重复身份或重复收录同一入口返回 `resource_conflict`。只有 workbook 可声明 `includes`。引用缺失或出现依赖环返回 `invalid_reference` |

### 项目原则入库（principle-import）

`import-principle` 接受已审定且正文非空的 UTF-8 草稿。正式入口为当前项目的 `docs/knowledge/principles/<scope>/<name>/PRINCIPLE.md`。默认创建，`--replace` 只更新已存在的目标。

普通项目的 ID 为 `project:principle:<scope>/<name>`。仅当目标项目自身声明并拥有上述 core 资源根时，使用 `core:principle:<scope>/<name>`，按既有 core 清单预检并发布正文，不另建项目声明。CLI 自身的来源不授予跨项目写入权限。入库不写入安装包、兼容材料或其他工作树。

1. 预检草稿、目标路径、创建或替换条件及项目资源声明。用草稿作为目标路径的候选入口，校验身份和全部分支引用。替换时以该路径的新头部校验。预检失败时保留原声明和原正文。
2. 预检通过后，按需发布项目资源声明，再按草稿原始字节原子写入正式入口。
3. 从实际项目目录复核新 ID 解析到正式入口。成功返回 `resourceId`、`entryPath` 和 `operation`（`created` 或 `updated`）。其他 workbook 的引用闭包由 `handbook validate` 检查。

## 运行约束与可靠性

声明与正文分别发布。发布阶段发生 I/O 错误或写后发现失败时，`error.current` 给出 `packagePath`、`entryPath` 及 `packageWritten`、`entryWritten`。写入标记为 `true` 表示已确认发布，`false` 表示未发布，`null` 表示状态无法确认。调用方据此核对文件，再决定重试创建或替换。[入库错误与恢复协议](../../src/trigrams_toolkit/resources/handbook/PROTOCOL.md)

仅含 `description` 的既有原则可直接使用。读取仍含顶层 `decision`、`question` 或 `suitable` 的原则头时，目标 CLI 返回 `invalid_schema` 并标出入口路径。维护者将问句与场景整理到 core 的 judgement 文档，按实际适用性为原则填写稳定引用。

资料分发切换不改变作者格式、资源 ID、引用与调用顺序。升级和回退均不触发项目重装配。[维护与发布](../maintenance.md)

| CLI 与 Skill 组合 | 读取契约 |
| --- | --- |
| 新 CLI 配旧版、新版或未安装的 Skill | 依照来源选择规则读取 core，旧目录不覆盖或重复注册资料。 |
| 旧 CLI 配新版 Skill | 从唯一维护源生成兼容材料，在实际分发的 `skills/principles/principles`、`skills/principles/judgements` 与 `skills/workbook/workbooks` 保留原文及附件。Skill 可沿用旧命令，无需 `locate`。 |
| 任一组件回退 | 按回退后的组合选源。旧 CLI 与旧 Skill 继续沿用全局安装目录。 |
