---
artifact-id: artifact_kGTEjWz3Ak
moduleId: module_NYm9eZ5V96
featureIds:
- feature_3paDh7pBMn
- feature_FLzP7wEskv
- feature_iet4S4IOIE
- feature_nYo3Pqyz5e
---
# plan-toolkit Implementation Spec

## 模块定位与边界

`plan-toolkit` 是 CLI 工具层的 Flow Plan 调度入口。模块编译声明快照、检查依赖、查询交接并记录进展。Agile Plan 的进展由对应工作流维护。项目根约定见 [DEVTECH](../../DEVTECH.md)。

## 核心契约与代码声明

`summary.md` 和 `tasks/<TASK>/task.md` 保存调度与交接声明。模块维护 Plan 目录中的 `plan.json`，其中的声明快照源于文稿，Plan 与 Task 进展由状态命令写入，Stub 阶段从 Task 状态推导。持久化结构见 [Plan Schema](../../src/trigrams_toolkit/resources/plan/plan.schema.json)。

单个 Task 的 Spec 定位由 CLI 装配，通过 [project-state 的 `locate_identity`](project-state.md)在同一项目根查询。

```python
# trigrams_toolkit.plan.model
class Status(StrEnum):
    PENDING = "pending"
    DOING = "doing"
    REWORK = "rework"
    BLOCKED = "blocked"
    DONE = "done"
    CANCELLED = "cancelled"

# trigrams_toolkit.plan
class PlanService:
    def __init__(self, root: Path) -> None: ...
    def validate(self, *, sync: bool = False) -> JsonObject: ...
    def get_tasks(self) -> JsonObject: ...
    def inspect(self, target: str | None = None,
                locate_spec: Callable[[str], JsonObject] | None = None,
                *, full: bool = False) -> JsonObject: ...
    def update(self, target: str | None, record: JsonObject) -> JsonObject: ...
```

```text
plan-toolkit validate PLAN [--sync]
plan-toolkit get-task PLAN
plan-toolkit inspect PLAN [TASK] [--full]
plan-toolkit mark PLAN [TASK] STATE [--note TEXT]
plan-toolkit block PLAN [TASK] --reason TEXT
plan-toolkit cancel PLAN [TASK] --reason TEXT
```

`PLAN` 为项目内的 Plan 目录。状态命令省略 `TASK` 时以 Plan 为目标。`mark` 接收 `pending`、`doing`、`rework`、`done`，阻塞与取消通过各自的命令写入。业务成功退出码为 0，结果在 JSON 的 `data` 中。失败退出码为 1，`error` 给出错误码、消息及可用的阻因。格式见[命令声明](../../src/trigrams_toolkit/resources/plan/commands.json)。

## 运行机制与关键设计

### 生命周期与驱动机制

每次调用从 Plan 文稿建立调度关系，再读取快照。缺少快照时，`inspect` 可只读预览初始进展。普通 `validate`、`get-task` 和状态命令在此情形下返回 `missing_state`。已有快照的声明与文稿不一致时，这些命令及 `inspect` 均返回 `definition_out_of_sync`。使用 `validate --sync` 编译声明。

### 关键算法与规则

- **plan-validation** Task 的 `dependsOn` 和 `fills`／`uses` 对安装者的等待合成有向图。每个 Stub 恰有一个安装者与一个不同的装填者。校验拒绝未知引用和环，并按拓扑顺序检查取消后的完成路径。同步保留既有进展，拒绝改动在做或已完成 Task 的调度声明，或丢弃已交付阶段的 Stub。
- **task-readiness** 候选来自尚可调度的 Plan 中状态为 `pending` 或 `rework` 的 Task。显式前置 Task 应为 `done`，所需 Stub 应已安装。工具按 Task ID 返回就绪项，并说明未满足的前置或人工阻因。
- **progress-inspection** 默认提供精简状态，`--full` 补充声明及路径。查询单个 Task 时，完整视图还返回 Task 和相关 Stub 的正文。Task 的 Spec 定位失败逐条记录在 `data.specs[].error`，其余交接信息仍可读取。
- **status-transitions** 状态命令替换目标当前状态及说明。Stub 从安装者与装填者的完成情况推导为 `uninstalled`、`installed` 或 `filled`。回退或取消会重算 Stub，破坏在做或已完成 Task 的前置条件时拒绝提交。Plan 完成要求所有 Task 已完成或取消，且全部保留 Stub 已装填。

## 运行约束与可靠性

快照同步和状态写入先预检，在 `.plan.lock` 内重新读取和校验，再原子替换 `plan.json`。锁冲突返回 `lock_busy`。Task 及派生 Stub 状态一次发布。阻塞和取消可保留异常进展，后续调度前应校验完成路径。状态与输出边界见 [Plan 调度与状态契约](../../src/trigrams_toolkit/resources/plan/PROTOCOL.md)。
