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

`handbook` 是 CLI 工具层的资料入口，供工作 Agent 查找、加载和校验 workbook 与 principle。模块也负责将已审定的原则草稿发布到当前项目。Skill 由宿主发现，扩展资料由项目装配流程固定版本。项目根约定见 [DEVTECH](../../DEVTECH.md)。

## 核心契约与代码声明

资料目录读取全局 core Skill、已登记的扩展快照及项目 `docs/resources.json`。扩展快照以项目安装记录为准，记录读取见 [harness-install Spec](harness-install.md)。项目资源声明和正式原则入口由本模块在入库时维护。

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
    def validate(self) -> dict: ...

# trigrams_toolkit.handbook.location
def installed_extensions(project: Path, record: dict | None, schemas: SchemaCatalog,
                         *, guides: bool = True) -> list[ProviderPackage]: ...
```

`installed_extensions` 按记录核对扩展声明的身份与版本。调用方可用 `guides=False` 请求只含扩展声明的包。

```text
handbook scopes [--kind KIND]
handbook list [--kind KIND] [--scope SCOPE [SCOPE ...]]
handbook load ID [ID ...]
handbook validate
handbook import-principle FILE --scope SCOPE --name NAME [--replace]
```

`KIND` 为 `workbook` 或 `principle`。各命令可用 `--agent` 选择全局资料来源，默认沿用项目安装记录或 `codex`。业务成功退出码为 0，JSON 结果在顶层给出 `ok: true` 与该命令的字段。业务失败退出码为 1，并在 `error` 中给出错误码和消息。参数与格式见[命令声明](../../src/trigrams_toolkit/resources/handbook/commands.json)和[资料 Schema](../../src/trigrams_toolkit/resources/handbook/guides.schema.json)。

## 运行机制与关键设计

### 生命周期与驱动机制

读命令按项目和目标 agent 装配一次目录。入库走独立写入流程：先预检输入与目标，发布声明和正文后，再通过同一目录执行全库校验并确认新身份可发现。

### 关键算法与规则

- **resource-discovery** 资源 ID 由来源、入口类型和路径或已有声明确定。同一 ID 与同一物理入口均应唯一。每次 `--scope` 接受一个或多个 scope，选项可重复。`list` 按给定 scope 的并集筛选资源。`list` 仅读取入口头信息：未声明 `decision` 的条目放入 `resources[]`（仅含 `resourceId` 与 `description`）；命中声明 `decision` 的原则时，按 `decision` 升序额外返回 `decisions[]`，并从全目录补全该 `decision` 下跨 `scope` 的全部分支（按首次出现的 `suitable` 条件归组，保留各条目的 `resourceId` 与 `description`）；未命中时省略 `decisions`。
- **resource-loading** 完整 ID 精确匹配，短名应在当前目录唯一。批量加载按依赖先于引用者的顺序展开 workbook 的 `includes`，跨入口按完整 ID 去重。任一入口缺失、歧义或依赖无效时，整批失败。短名歧义的 `resource_conflict` 返回候选完整 ID。
- **resource-validation** 按入口类型校验目录布局、文件头、身份、`includes` 引用与决策问题一致性。principle 固定为两级目录，读取头信息时清理字符串与列表元素的首尾空白，按需成套声明 `decision`、`question` 与 `suitable`；只有 workbook 可声明 `includes`。缺失引用、循环依赖或同一 `decision` 下 `question` 不一致均使校验失败，其中问题冲突返回 `resource_conflict` 及冲突原则的完整 ID。
- **principle-import** 接受已审定的 UTF-8 草稿，原样发布至 `docs/knowledge/principles/<scope>/<name>/PRINCIPLE.md`，正式 ID 为 `project:principle:<scope>/<name>`。默认创建，已有目标应显式使用 `--replace`，且该选项要求目标已存在。

## 运行约束与可靠性

入库预检拒绝冲突或越界写入。发布阶段先维护资源声明，再原子替换原则文件，两次写入各自生效。写入后任何一步（含发现与全库校验）失败，`error.current` 标明声明与正文的路径和可确认的写入状态，调用方据此核对后重试。错误分类与恢复条件见 [Handbook 协议](../../src/trigrams_toolkit/resources/handbook/PROTOCOL.md)。
