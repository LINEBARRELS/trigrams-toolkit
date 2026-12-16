# 项目文档与目录

按[项目配置与接入](../WORKBOOK.md)选定的范围维护项目资料。先找现有文档与约定路径，同一主题优先更新原文。编辑中文技术文档前使用 `doc-polish`。

## 选择文档

按已确认的项目事实和设计填写。下表给出默认位置。目录随实际内容建立，除非用户明确要求预留，否则不创建空文件或 `.gitkeep`。设计未定时保留待决问题，不为填满模板推定产品或技术选择。

| 资料 | 何时维护 | 写入内容 |
| --- | --- | --- |
| [PRODUCT.md](../assets/templates/PRODUCT.md) | 产品定位或范围已有结论 | 目标用户、场景、产品范围和跨功能业务术语 |
| [DEVTECH.md](../assets/templates/DEVTECH.md) | 技术栈、工程组织或架构已确定 | 已选技术、架构层及全局技术术语。未落地的设计标明为规划 |
| [DESIGN.md](../assets/templates/DESIGN.md) | 已有视觉或交互约定 | 沿用模板的英文二级标题与顺序，按用户语言填写适用章节。已确定的 `tokens` 与正文一致 |
| [AGENTS.md](../assets/templates/AGENTS.md) | 建立或完善 Agent 的工作入口 | 项目概况、结构、开发与验证、约束及项目术语 |

已有架构文档按实际路径引用。新增架构设计与模块契约交给 `architect`，默认位置为 `docs/ARD.md` 和 `docs/implementation-specs/`。接入时不生成空白 ARD。

决策与复盘分别放在 `docs/knowledge/decisions/` 和 `docs/knowledge/retrospectives/`。计划、研究草稿、参考资料和归档分别使用 `docs/plans/`、`docs/research/`、`docs/references/` 和 `docs/archives/`。只为本次实际产出创建目录。

## 编写 AGENTS.md

先确定本次文档和目录的实际位置，再按[模板](../assets/templates/AGENTS.md)补充入口。保留项目已有的有效规则、术语和自定义结构。模板注释供编写时参考，交付前删除注释、占位符和不适用的可选章节。

- **项目术语**是固定章节。将查阅、定义与更新规则保留在正文中，按项目实际文档填写术语来源。尚无专有术语时也保留该章和规则。
- 导航只列真实存在且有用的路径，说明何时查阅。加入扩展时合并其专属入口。使用 Claude 时，在根 `CLAUDE.md` 中引用 `AGENTS.md` 并保留原有 Claude 规则。
- 命令按项目需要选写，注明运行目录、前提和用途。仅将实际运行成功的命令标为已验证。工具包 CLI 按用途介绍即可。
- 项目约束聚焦会影响日常工作的具体事项。安装记录、全局配置和 Skill 清单留在各自的维护位置。
