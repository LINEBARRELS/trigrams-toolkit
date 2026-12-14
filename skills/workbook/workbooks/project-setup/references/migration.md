# 存量迁移与归档

仅在用户明确要求整理存量资料、生成迁移清单或归档旧文档时，按指定范围调查。已明确要归档的路径可直接按[归档与登记库重建](#归档与登记库重建)处理。

## 存量信息调查

只读核对相关项目入口、文档和 Git 历史。调查范围涉及 Plan 或归档原件时，直接检索项目约定的对应目录（默认 `docs/plans/` 和 `docs/archives/`）。全仓搜索可能跳过这些目录。

涉及已启用扩展时，按[扩展管理](extensions.md)定位对应的 `extension-setup-<extension>/SKILL.md`，将第 4 节的领域建议并入清单。

| 目标类别 | 搜寻线索 | 建议处置方式 |
| --- | --- | --- |
| 核心项目文档 | 旧项目介绍、需求说明、视觉规范、技术总纲 | 提炼仍有效的内容补入 `PRODUCT.md`、`DESIGN.md`、`DEVTECH.md`；架构边界与 `docs/ARD.md` 交由 `architect` 承接 |
| Implementation Spec | 模块设计、接口／状态方案及对应代码 | 原件归档至 `docs/archives/coding-specs/`；结合代码核验后按 `architect` 模板整理 |
| decisions | ADR、方案对比、PR 讨论与关键提交 | 提炼仍影响决策的问题、选择与理由，写入 `docs/knowledge/decisions/`（保留原历史标签） |
| retrospectives | 故障、返工、发布记录及 Git 区间 | 提炼有证据的变更与结果，写入 `docs/knowledge/retrospectives/`（有 Git 区间时可用 `core:workbook:git-history`） |
| 项目 workbooks / principles | 旧 Runbook、维护规范、重复评审准则 | 只列出 core 与扩展尚未覆盖的内容。定制 workbook 用 `core:workbook:meta`。原则候选先列入清单，仅在用户显式调用 `principle-maintenance` 时起草，经用户审定后入库 |
| 模块 KNOWLEDGE | 代码旁局部经验与旧交接说明 | 核实后提炼非强制建议写入模块内 `KNOWLEDGE.md` |
| 在途 Plan / TODO / 分支 | 旧 Plan、路线图、未完成分支与已落盘产物 | 列出仍有效的目标与验收缺口，按需交给后续工作 |

研究与外部资料保留来源；实现与旧设计冲突时写入清单待确认。

## 建议清单与确认

结合核心与已启用扩展的调查结果，在项目根编写 `migration/checklist.md`（按主题拆分时放在 `migration/` 下，编辑前使用 `doc-polish`），用可勾选条目列出：

| 清单内容 | 说明 |
| --- | --- |
| 来源与发现 | 具体路径或条目、发现的有效信息与迁移价值 |
| 建议处置与去向 | 保留、提炼、归档或交由后续 Plan／`architect` 承接，注明原件去向与目标路径 |
| 身份与状态 | 已有 `.project-state/state.json` 或旧 Plan 的留用、归档或重建建议 |
| 风险与待确认项 | 规则冲突、在途写入者、已知失败与待用户拍板事项 |

清单可单独交付。按用户已选定的范围继续，处置方式未定时先确认。

- **仅保留清单**：结束本次工作，后续按需推进。
- **执行部分或全部条目**：仅按用户确认的条目执行归档、提炼与状态重建。
- **转交正式规划**：将大范围重构或架构迁移交由 `to-plan` 建 Plan 追踪。

## 归档与登记库重建

### 退役资料归档

归档前确认相关写入者已停工。将确认退役的原件移入对应分类目录，保持正文不变，记录原路径与归档路径（仅创建实际使用的目录；领域资料遵循对应扩展第 4 节说明）：

| 原件类型 | 归档目录 |
| --- | --- |
| 被新标准 Spec 接替的旧代码设计 | `docs/archives/coding-specs/` |
| 旧入口、类 Plan 与开发过程记录 | `docs/archives/development-records/` |
| 已确认退役的项目工具 | `docs/archives/tools/` |
| 有保留价值的旧中间数据 | `docs/archives/intermediate-data/` |

### 保留或重建 `.project-state/state.json`

- 现有 `.project-state/state.json` 符合现行格式时直接沿用；自定义路径或共享登记库按确认方案迁回项目根 `.project-state/state.json` 后核对定位。
- 旧登记库格式不兼容或需重建时，先用 `harness-install archive` 移走旧运行状态，再按实际活动正文重建登记：
  1. `project-state register module` / `register feature` 登记架构节点。
  2. `project-state register artifact` 按类型（如 `core:architecture-spec` 或扩展领域类型）登记活动正文，必要时用 `project-state relate` 登记关系。
  3. 同一成果延续时保持原 ID；合并、拆分或重编时分配新 ID。归档原件保留原文件头，登记库只记录活动正文。
- 登记变更后运行 `project-state validate`，用 `project-state locate <Artifact ID>` 核对受影响的活动正文可达。更新已有清单的完成状态与 [AGENTS.md](project-docs.md) 中受影响的路径和术语引用。
