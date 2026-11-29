---
artifact-id: artifact_jqaPSvjhU0
moduleId: module_0PrfHPUumY
featureIds:
- feature_esdxDit3vQ
- feature_ulLF4q6pXl
- feature_27G4Cs2L2k
---
# harness-install Implementation Spec

## 模块定位与边界

`harness-install` 是 CLI 工具层的项目装配入口。模块预览并应用扩展资源，按需补齐全局 Skill，也可归档明确指定的项目内路径。Vercel skills 管理 Skill 安装位置，项目文稿与 Registry 继续由各自的维护入口负责。项目根约定见 [DEVTECH](../../DEVTECH.md)。

## 核心契约与代码声明

模块维护 `.agents/harness.json` 及其中登记的受管文件。扩展快照保存在 `.agents/extensions/<extension>/`。安装记录采用版本 2，保存目标 agent、扩展版本、修订号和受管文件基线。记录、预览与回执的结构见[安装 Schema](../../src/trigrams_toolkit/resources/installation/installation.schema.json)。

模块复用 `GuideCatalog` 检查候选资料及其引用。读取方通过 `read_installation` 取得已装配记录，快照资料发现见 [handbook Spec](handbook.md)。

```python
# trigrams_toolkit.installation.installation_sources
INSTALLATION = ".agents/harness.json"
def read_installation(project: Path, schemas: SchemaCatalog) -> dict | None: ...
```

`read_installation` 在记录缺失时返回 `None`，记录无效时抛出 `ProtocolError`。读取兼容版本 2 中的旧 `platforms` 字段，后续装配提交现行格式。

```text
harness-install install preview --input FILE
harness-install install apply --input FILE --request-id REQ_ID --expected-revision REVISION
harness-install archive PATH [PATH ...]
```

装配输入为 JSON 对象，`--input -` 从标准输入读取。安装命令输出包含 `operation`、`requestId` 的 JSON 信封。归档命令的成功结果在 `data` 中返回归档目录与原相对路径。业务成功退出码为 0，失败为 1。字段定义见[命令声明](../../src/trigrams_toolkit/resources/installation/commands.json)与[输入 Schema](../../src/trigrams_toolkit/resources/installation/cli.schema.json)。

## 运行机制与关键设计

### 生命周期与驱动机制

- **extension-installation** 预览在项目根解析来源并计算路径变更，只读返回新增、替换、移除与冲突。应用接收完整预览和 `confirmedBy`。核对项目根后加锁，复核修订号和变更基线并重新计算预览，再备份旧文件、发布受管文件与安装记录。
- **global-skill-installation** 首次装配、增补或同步时，应用在安装锁内、项目写入前补齐目标 agent 缺少的全局 Skill。补齐可调用 `npx`。补齐失败时项目受管文件和安装记录尚未发布。
- **project-archive** 先检查全部选定路径存在、互不重叠并且位于项目内，再移动到 `.harness-archive/<批次>/`，保留相对路径。此阶段将内容视为原件，状态重建由迁移工作流执行。

### 关键算法与规则

- `extensions` 指期望保留的完整集合。省略时沿用现有集合，空集合清除已装配扩展。未被登记为受管材料的文件由项目保留。
- 应用和卸载都核对受管文件的已安装内容基线。基线冲突返回 `local_modification`。预览与当前修订或来源不一致时返回 `revision_conflict` 或 `basis_changed`，调用方重新生成预览。
- 仅最近一次已提交且基线修订仍匹配的原样请求可重放回执。同一已提交请求 ID 对应不同参数时返回 `request_conflict`。

## 运行约束与可靠性

装配备份和回执留在 `.harness/previous/`，安装记录在受管材料之后发布。写入失败时回退已尝试的项目路径。中断遗留 `applying` 回执时，后续应用返回 `recovery_required`，恢复以回执和备份为依据。

归档中途遇到 I/O 错误时，尝试将已移动的路径移回原处。运行条件与恢复语义见[装配与归档协议](../../src/trigrams_toolkit/resources/installation/PROTOCOL.md)。
