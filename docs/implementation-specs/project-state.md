---
artifact-id: artifact_tFvIDNvMc0
moduleId: module_KMWjJKo1Gj
featureIds:
- feature_pnZtHTlel2
- feature_afI6IsUnSs
- feature_rnIufYtKgp
- feature_eqGM5t4svq
---
# project-state Implementation Spec

## 模块定位与边界

`project-state` 是 CLI 工具层的架构索引入口。模块登记 Module、Feature 与 Artifact，维护归属和额外关系，并按稳定 ID 定位成果。Artifact 内容由各文稿维护者编写，Plan 调度状态由 [plan-toolkit](plan-toolkit.md) 管理。项目根约定见 [DEVTECH](../../DEVTECH.md)。

## 核心契约与代码声明

模块维护项目根的 `.project-state/state.json` 和已登记文稿中的身份与归属字段。索引采用 Schema 版本 1。类型与关系声明来自随包 core 类型、项目资料声明和已装配扩展。读取扩展时复用 [harness-install 的安装记录](harness-install.md)及 [handbook 的扩展声明入口](handbook.md)。

```python
# trigrams_toolkit.state.model
class Module(TypedDict):
    id: str
    name: str

class Feature(Module):
    moduleId: str

class Artifact(TypedDict):
    id: str
    kind: str
    title: str
    locatorHint: str
    identityMode: Literal["frontmatter", "manifest"]
    moduleId: NotRequired[str]
    featureIds: list[str]

Edge = TypedDict("Edge", {"kind": str, "from": str, "to": str})

class RegistryState(TypedDict):
    schemaVersion: int
    modules: list[Module]
    features: list[Feature]
    artifacts: list[Artifact]
    relations: list[Edge]

# trigrams_toolkit.state.views, trigrams_toolkit.state
LocateResult = ModuleView | FeatureView | LocatedArtifactView
def locate_identity(project_root: Path, identity: str) -> LocateResult: ...
```

`locate_identity` 供 Plan 交接等调用方在同一项目根查找目标，定位失败抛出 `ProtocolError`。存储字段见[架构索引 Schema](../../src/trigrams_toolkit/resources/state/state.schema.json)，公共投影见[输出 Schema](../../src/trigrams_toolkit/resources/state/cli.schema.json)。

```text
project-state register module NAME [--id ID]
project-state register feature NAME [--module MODULE_ID] [--id ID]
project-state register artifact PATH [--kind TYPE] [--module MODULE_ID] [--feature FEATURE_ID]...
project-state summary
project-state find [TEXT] [--id ID]... [--path PATH] [--kind TYPE] [--module MODULE_ID] [--feature FEATURE_ID] [--limit N] [--offset N]
project-state list [--kind TYPE]
project-state locate ID
project-state related ID [--direction DIRECTION]
project-state relate FROM RELATION TO [--remove]
project-state validate
```

结果在 `data` 中。失败时，`error` 给出错误码、消息及可用的定位信息。参数和各命令输出见[命令声明](../../src/trigrams_toolkit/resources/state/commands.json)。

## 运行机制与关键设计

### 生命周期与驱动机制

命令按项目根打开索引，缺少索引时使用空状态。读命令按需定位文稿。写命令持有索引锁，读取当前状态并校验候选。登记 Artifact 时先将身份与归属写入 Markdown 文件头或 JSON 成果清单，索引随后独立原子替换。清单的成员文件由各自维护者管理。

### 关键算法与规则

- **entity-registration** Module 与 Feature 以 ID 识别，改名沿用原 ID。新 Feature 应指定所属 Module。Artifact 登记复用 YAML 头或清单中的身份，类型以索引为准。传入 `--module` 会以本次全部 `--feature` 替换归属列表，省略归属参数则沿用已登记值。Feature 均应属于该 Module。
- **entity-query** `summary` 只计数。`find` 按条件分页返回登记摘要，`--path` 仅读取指定文稿的身份，不展开清单成员。`list` 返回基础视图。`locate` 只查询目标，`related` 按方向查询直接邻接。这两条命令按 ID 定位到唯一正文，可在 `docs/`、`plans/` 及登记路径提示中查找。缺失正文返回 `invalid_reference`，重复身份返回 `identity_conflict`。
- **relation-management** 归属关系从登记结果派生。额外关系的端点、类型、基数与环约束由声明约束，重复增删按当前状态收敛。
- **registry-validation** 校验全局身份、归属边和额外关系。每份 Artifact 应有唯一原件，原件中的归属应与索引一致。手改文稿归属会返回 `declaration_changed`。

## 运行约束与可靠性

文稿与索引分别落盘。如果文稿已写入而索引发布失败，以原路径和参数重试登记会复用文稿中的 ID。新建 Module 或 Feature 的结果不确定时，先用 `find` 按名称和归属核对再决定是否重试。定位、写回及查询视图的边界见 [Project State 协议](../../src/trigrams_toolkit/resources/state/PROTOCOL.md)。
