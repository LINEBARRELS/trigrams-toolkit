# Trigrams toolkit 体系架构

## 1. 日常工作

Agent 根据用户目标和项目约定开展工作。已有设计依据写清预期行为和验收条件时，可直接实施并验证，无需先创建 Plan。

只安装 CLI 即可用 `handbook` 查阅核心资料。核心 Skill 可装在项目内或全局。即使项目没有装配记录，也能用已安装的 `principles` 查阅原则，或用 `workbook` 加载工作方法。

项目接入后，`.agents/harness.json` 记录目标宿主、已启用的扩展和受管文件基线。项目文档与目录按需维护。接手工作时先看项目入口，具体环境是否就绪按实际配置和资源核实。

| 组成 | 职责 |
| --- | --- |
| 项目资料 | 记录产品目标、设计约定、术语与交付依据 |
| principle 与 judgement | 提供判断标准，按场景列出候选原则 |
| workbook | 说明一类工作的适用条件、做法、交接与验收要求 |
| Skill | 定义专项行为，按需加载资料、调用工具 |
| Plan | 在分阶段交付、持续追踪或独立审核时组织工作 |
| CLI | 提供资料检索、身份登记、计划状态管理与项目装配能力 |

## 2. 计划与协作

Plan 将目标分为可独立验收的交付单元（Stub）。创建 Plan 时默认采用 `agile` 模式，以 `summary.md` 组织工作。仅在用户明确指定时采用 `flow` 模式，进一步拆分 Task 并用 `plan-toolkit` 校验依赖。

具体入口见[能力选用指南](capabilities.md)，进度核对见[查阅依据](contracts.md#plan-与归档检索)。

## 3. 原则与工作方法

- **原则**按 `principles/<scope>/<name>/PRINCIPLE.md` 组织，完整 ID 为 `<source>:principle:<scope>/<name>`。头部 `description` 说明适用场景。
- **场景判断**在核心资料库的 `judgements/<name>/JUDGEMENT.md` 定义。各来源的条件原则通过 `judgementBranches` 引用 `{judgement, branchId}`。`handbook list --kind principle --scope <分类>` 在 `judgements[]` 中列出命中的问题及跨分类候选。
- **工作方法**通过 `includes` 声明必读的 workbook、principle 或 judgement。`handbook load` 递归返回这些依赖的正文，按完整 ID 直接复用。

按场景查阅适用的原则正文。不同来源的要求冲突时，对照适用条件说明分歧与影响，不能按目录顺序决定优先级。

## 4. 项目知识分层

| 资料 | 维护方式 |
| --- | --- |
| 正式成果（Artifact） | 现行设计与交付物各自维护唯一正文，身份与关系通过 `project-state` 登记 |
| 项目原则 | 用户显式调用 `principle-maintenance` 后，在 `docs/research/principle-drafts/` 起草。经审定后用 `handbook import-principle` 入库 |
| 模块经验 | 模块内的非强制建议记入 `KNOWLEDGE.md` |
| 决策与复盘 | 决策记录保留方案选择、约束与代价。复盘记录关键变更、背景与结果 |
| 研究与参考资料 | 保留探索过程和外部来源；收敛结论经确认后可用于工程实施，长期约定写入正式设计 |
| Plan 与过程证据 | 记录当次目标、交接与审核结果，已完成的历史记录保留原样 |

## 5. 包层次与分发边界

| 来源 | 安装与读取方式 |
| --- | --- |
| 核心 Skill | Vercel skills 安装到项目或全局。`principles` 和 `workbook` 保留旧 CLI 使用的兼容材料 |
| CLI 包 | Python 包 `trigrams-toolkit` 提供四个命令、协议、核心类型和 core 资料 |
| 外部依赖 | 首次装配、增补或同步时，`harness-install install apply` 按[预览选定的范围](deployment.md#装配时的依赖范围)补齐 `answer-me-with-html` 与 `smell-check` |
| 项目扩展 | Vercel skills 将扩展 Skill 安装到项目。`harness-install` 将接入 Skill 的 `assets/` 装配到 `.agents/extensions/<extension>/` |
| 项目自建资料 | 项目通过 `docs/resources.json` 声明自建资料目录 |

`handbook` 每次只读取一个 core 来源。目标是工具包自身时，使用该工作树的 `toolkit.json` 声明的正式知识库。其他项目使用 CLI 包内的 core，源码或可编辑安装读取 CLI 所在源码树的正式知识库。Skill 的安装位置不影响选源。

`handbook` 同时读取已启用的扩展快照和项目自建资料。更新扩展 Skill 后，项目继续使用原快照，直到显式预览并应用同步。
