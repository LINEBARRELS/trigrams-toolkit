# 身份登记与回写

仅在获授权的正式交付，且涉及新建正式文件、新建/改名架构实体或调整归属/覆盖关系时执行。已读过本规范后直接沿用，不重复读取。

## 登记顺序与命令

1. **Module**：新建时运行 `project-state register module "<Module 名称>"`，将返回的实体 ID 回填至 ARD 对应节点。已有 Module 改名时带 `--id <已有 Module ID>` 保持身份（框架模块名称不含 `（Arch）`）。
2. **Feature**：新建时运行 `project-state register feature "<Feature 名称>" --module <Module ID>`，将返回的实体 ID 回填至 ARD 对应节点。已有 Feature 改名或调整归属时传入原 `--id` 与目标 `--module`。
3. **Implementation Spec**：运行 `project-state register artifact <Spec 路径> --kind core:architecture-spec --module <Module ID>`，以重复的 `--feature <Feature ID>` 提交本 Spec 覆盖的 Feature 列表。工具自动分配并维护文稿头中的身份与归属，将类型保存在索引。
4. **DEVTECH / ARD**：运行 `project-state register artifact <文稿路径> --kind core:code-architecture`。

更新既有 Spec 时沿用已有身份。登记成功后再回填 ID 或继续使用该身份。

## 状态核对

写入结果不确定时，先按下表核对，避免直接读取 `.project-state` 或全量 `list`。同名节点需核对 ID 和归属。

| 需要确认 | 命令 |
| --- | --- |
| 登记数量 | `project-state summary` |
| ARD、DEVTECH 或 Spec 是否登记 | `project-state find --path <文稿路径>` |
| 已知 ID 是否登记 | `project-state find --id <ID> [--id <ID>...]` |
| 模块或其下的功能 | `project-state find --kind module "<名称>"` 或 `project-state find --kind feature --module <Module ID>` |
| 某个 Feature 的 Spec | `project-state find --kind core:architecture-spec --feature <Feature ID>` |

`find` 默认返回 limit 为 20 条，结果量大时优先加条件、缩小范围。需要正文路径时用 `locate <ID>`，需要查询一跳关系时用 `related <ID>`。参数见 `project-state <子命令> --help`。
