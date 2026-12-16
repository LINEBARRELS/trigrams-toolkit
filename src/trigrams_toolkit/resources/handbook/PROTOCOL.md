# Handbook

`handbook` 提供 workbook、principle 与 judgement 的目录、正文加载和声明校验，并将已审定原则草稿写入项目正式库。Skill 使用宿主发现入口。

## 命令

| 命令 | 参数与结果 |
| --- | --- |
| `scopes` | 可选 `--kind workbook\|principle\|judgement`。`scopes[]` 去重并排序。judgement 的 scope 取自引用它的可见原则。 |
| `list` | 可按 `--kind workbook\|principle\|judgement` 和 `--scope SCOPE [SCOPE ...]` 筛选。`--scope` 可重复，精确匹配给定名称的并集。各类型的返回字段见下文。 |
| `load ID [ID ...]` | 接受一个或多个完整 ID 或唯一短名。返回所选资料及 workbook 显式依赖的完整 ID 和全文。 |
| `locate ID` | 按 `load` 的规则解析单个完整 ID 或唯一短名。只读返回完整 `resourceId` 与入口文件的绝对 `entryPath`，不展开依赖。命令退出后仍可按入口目录读取附件。 |
| `validate` | 校验入口布局、头部、身份、judgement 分支引用和 workbook 的 `includes`，返回 `checkedSources` 与 `resourceIds`。 |
| `import-principle FILE --scope SCOPE --name NAME [--replace]` | 将已审定草稿入库。返回 `resourceId`、绝对 `entryPath` 和 `operation`（`created` 或 `updated`）。 |

读命令合并 core、项目扩展快照和自建资料。无需先安装 Skill 或接入项目即可读取 core。principle 的 scope 取 principles 下一级目录的完整名称，`programming-workflow` 与 `programming-design-architecture` 平级且精确匹配。workbook 的 scope 取入口父目录名中第一个连字符前的部分，无连字符时取完整目录名。workbook 的 includes 可跨分类加载。

可在任意目录用 `-h` 或 `--help` 查询参数，用 `-v` 或 `--version` 查看版本。帮助为纯文本，业务结果为精简 JSON。

### 资料清单

每次列表查询只读取资料入口位置和 YAML 头。顶层 `resources[]` 始终为数组，每项只含 `resourceId` 与 `description`，按完整 ID 排序。

- `list --kind workbook` 返回命中的工作方法。`list --kind principle` 在 `resources[]` 列出常规原则，命中条件原则时另附 `judgements[]`。省略类型时，返回 workbook 清单及原则菜单。
- 一个菜单问题只含 `question`、`branches`。每个分支只含 `when[]` 和 `resources[]`。对指定对象，任一场景适用即可选读该分支的候选。CLI 按稳定分支引用归组，维护标识保留在作者头中。
- scope 过滤确定直接命中的问题，再从全部可见来源补齐各问题的分支。问题按完整 judgement ID 排序，分支及场景沿用作者顺序。各分支内按原则 ID 去重、排序，跨分支保留各自的候选。仅展示有候选的分支，单个可见分支也保留场景。没有命中问题时省略 `judgements`。
- `list --kind judgement` 直接列出判断定义，`description` 取自问句。指定 scope 时只列该范围内原则引用的定义。省略 scope 时也列出尚无原则引用的定义。

### 原则入库

`import-principle` 从目标项目根运行。`FILE` 从当前根解析，也接受已审定草稿的绝对路径。输出始终位于当前根。scope 和 name 使用现有英文小写连字符 token 规则。

正式入口为 `docs/knowledge/principles/<scope>/<name>/PRINCIPLE.md`。默认只创建新目标，已有目标返回冲突。`--replace` 只更新已有文件，目标缺失时报错。源文件与目标指向同一文件时拒绝入库。

普通项目使用 `project:principle:<scope>/<name>`，按下节维护项目声明。工具包源码仓库自身向已声明的核心原则根入库时，使用 `core:principle:<scope>/<name>`。以既有 core 清单预检，不创建或改写项目声明。入库不写安装包、Skill 或其他项目。

草稿可采用任意文件名，YAML 头按 principle schema 校验，正文为非空 UTF-8 文本。CLI 保留已审定文件的字节和源草稿。正文及目标身份的审定、正式引用和附件位置由调用工作流确认。

预检使用待发布的项目资源声明和草稿头，将目标路径视作新入口。创建与替换均先校验正式身份和草稿的全部分支引用。预检失败保留原声明与正文。通过后先写声明，再原子发布正文，并用实际目录确认正式 ID 指向目标文件。其他 workbook 的引用闭包通过 `handbook validate` 检查。成功响应含 `resourceId`、`entryPath` 和 `operation`（`created` 或 `updated`）。

### 项目资源声明

handbook 内部模块统一创建、合并和校验 `docs/resources.json`。调用方提供当前项目根及相对 docs 的资源根，原则入库请求 `knowledge/principles`。

缺少声明时，模块创建 schemaVersion 为 1、source 为 project、version 为 1.0.0、install 为空数组的声明文件，resourceRoots 包含请求的资源根。已有声明按 resourceManifest schema 和既有路径规则校验，保留有效字段、版本、安装声明及资源根，再补充缺项并去重。已有父级根覆盖请求路径时，不新增重叠根。请求的父级根会覆盖既有子级根时，预检返回 resource_conflict，保留既有声明；调用方先明确整理声明再重试。声明未变化时不写文件。有效自定义根保留，原则仍写入标准路径。

模块准备阶段不创建目录或文件。格式损坏、source 非 project、非法资源根或越界路径在写入前报错，并保留原声明。模块只维护通用资源声明，不处理原则正文与身份。

### 入库错误与恢复

入库错误包含 `error.code` 和 `error.message`。`error.conflicts` 列出可定位的冲突项。

| code | 入库条件 |
| --- | --- |
| `invalid_arguments` | 非法 scope/name、源文件与目标相同，或参数组合无效。 |
| `invalid_reference` | 草稿引用的 judgement 或分支不存在、源文件不可用、替换目标缺失，或资源来源无法读取。分支引用错误指明原则完整 ID 和引用的标识对。 |
| `invalid_schema` | 草稿头信息或正文格式无效、Package 不符合 schema。 |
| `invalid_json` | Package JSON 损坏或包含重复键。 |
| `identity_conflict` | 已有清单的 source 不是 project。 |
| `path_outside_root` | 声明、资源根或正式目标越过项目路径边界，或路径组成无效。 |
| `resource_conflict` | 创建目标已存在、既有资源根彼此重叠、请求资源根与既有子级根重叠，或发现链遇到重复身份、重复物理入口。 |
| `io_error` | 读取、目录创建或文件发布时发生普通 I/O 错误。 |

输入、声明与目标冲突在修改前返回。文件分别复用既有原子发布能力；声明与正文不组成跨文件事务。先写声明，再写正文。普通 I/O 失败和写入后的发现失败保留已经发布的结果，不报告成功，也不自动回退已发布文件。

写入阶段失败时，`error.current` 返回绝对 `packagePath`、`entryPath`，以及 `packageWritten`、`entryWritten`。标记为 true 表示已确认该文件包含本次待写内容；false 表示未发布该文件；无法确认时为 null。声明无需变更时，packageWritten 为 false。仅调用模块时，错误包含该模块负责的 packagePath 和 packageWritten。错误码保留实际失败分类。

恢复时先核对 error.current 指向的文件。正文未发布时，保留草稿，修复失败原因后重试原创建或替换操作。正文已发布或状态无法确认时，先核对正文与声明，再决定是否用 `--replace` 重试或修复发现错误。未确认当前结果前，不把失败当作未写入。

### 批量加载与错误

单条与批量加载成功时均返回 `{"resources":[{"resourceId":"…","content":"…"}]}`。每项只含完整 ID 和入口文件的 Markdown 全文（含 YAML 头）。

入口按参数顺序遍历，workbook 的依赖按 `includes` 声明顺序递归展开，先于引用者返回。同一完整 ID 只读取并输出一次，包括多个入口共享的依赖，以及通过短名和完整 ID 重复选择的入口。

任一入口缺失、有歧义、格式非法或 `includes` 无效时，整批加载失败。`error.code` 与 `error.message` 保留原分类及定位信息。短名歧义返回 `resource_conflict`，消息标明出错输入，`error.conflicts[]` 按完整 ID 排序给出全部候选，可直接用于下一次加载。有其他冲突定位信息时，同一字段返回原定位对象。正文中的普通引用按条件读取。

## 作者格式

principle 位于 `principles/<scope>/<name>/PRINCIPLE.md`，完整 ID 为 `<source>:principle:<scope>/<name>`。头部必填非空 `description`。需要按场景筛选时，使用非空 `judgementBranches` 数组，每项是唯一的 `{judgement, branchId}`。前者取 core 判断文档的目录名。引用的定义或分支缺失时返回 `invalid_reference`。

judgement 由核心资料库 的 `judgements/<name>/JUDGEMENT.md` 定义，完整 ID 为 `core:judgement:<name>`。头部包含非空 `question` 和非空 `branches[]`。每个分支只含本定义内唯一的 `branchId` 及非空 `when[]`，其中各项为互不重复的非空场景文字。scope、原则目录名、judgement 目录名和分支 ID 使用小写连字符 token。校验前清理字段值和数组元素的首尾空白。

旧原则头使用的顶层 `decision`、`question`、`suitable` 返回 `invalid_schema`，错误指出入口路径。迁移时先建立判断定义，再将适用原则映射到稳定的分支引用。同一目录含多份旧头时，在配套资料副本中一并迁移，以目标 CLI 校验后再切换项目资料及扩展快照。仅含 `description` 的原则可直接使用。

workbook 的入口目录仍为 `<scope>` 或 `<scope>-<topic>`。`WORKBOOK.md` 的 YAML 头包含 `name`、`description` 和按需 `includes`；已被引用的 `resourceId` 保留，省略时使用 `<source>:workbook:<目录名>`。workbook 可显式包含三类资料。单独加载 principle 或 judgement 只返回自身，分支关联用于列表查询。

完整 ID 精确加载；principle 短名为 `scope/principle`，workbook 和 judgement 的短名为 ID 最后一段，均只在当前目录中唯一时可用。重复身份、短名歧义、缺失 includes 和 workbook 依赖环返回错误。校验不限制正文篇幅。

入口类型取自文件名。正文头与资源清单的结构由 `guides.schema.json` 定义。正文头只接受 schema 声明的键。

## 资源清单与安装

发行包内置 core，源码与可编辑安装直接读取对应源码树的正式知识库。工具包自身作为目标项目时，使用该工作树的 `toolkit.json` 所声明的 `docs/knowledge/resources.json`。已声明的 core 清单无效时返回错误，不回退或写入。普通项目中的同名目录不能替换 core。

一次查询只读取一个 core 来源。所有命令支持 `--agent`，省略时沿用项目安装记录或默认 `codex`。宿主和 Skill 安装范围不改变 core 来源。升级或回退 CLI 不要求刷新项目快照。

扩展声明在 `.agents/extensions/<extension>/extension.json`，保存扩展名、版本、资源根、安装映射及可选的成果和关系类型。handbook 按项目安装记录发现受管资料，保留 workbook 与 principle 的稳定身份和相对引用。上游 Skill 更新后，通过 [harness-install](../installation/PROTOCOL.md) 显式更新项目快照。

项目自有资料由 `docs/resources.json` 声明，其路径与版本由项目维护。
