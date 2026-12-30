# 基础配置与资源核对

在目标项目根核对 `.agents/harness.json` 的 `agent`、`extensions` 与实际资源。安装或恢复全局 CLI 和 core Skill 时查阅 `toolkit-steward` 的全局安装指引。

## 检查与修复

- 首次接入、修复受管文件或调整扩展时，按下方装配流程执行。已有配置符合目标时保留原状。
- 首次装配默认使用 `codex`，也可指定 `claude-code` 或 `pi`。已有项目默认沿用当前宿主和扩展。首次仅接入 core 可传 `extensions: []`，已有项目传空数组会停用全部扩展。
- 若需替换退役的 `.agents/harness.yaml`、`.agents/harness-lock.json` 或不兼容的旧安装记录，先停止相关写入。核对已确认的项目内相对路径，用 `harness-install archive PATH...` 归档至 `.harness-archive/<批次>/`。
- 核对项目自建资料与 `docs/resources.json` 中的 `project` 来源及 `resourceRoots` 是否一致。无自建资料时无需创建空声明。用户显式调用 `principle-maintenance` 并审定原则后，`handbook import-principle` 在入库时自动维护声明。

## 装配预览与应用

`.agents/harness.json` 与扩展快照由 `harness-install` 维护。输入格式可查阅子命令的 `--help` 与 `--help schema`。

1. 准备目标 `agent` 与完整扩展集合，运行 `harness-install install preview --input <输入文件>`。核对 `projectRoot`、受管路径的增删改与冲突。预览只读，可离线运行。
2. 核对授权覆盖范围。首次装配、增补或同步时，应用操作还可能联网补齐目标宿主全局的 `answer-me-with-html` 和 `smell-check`。已有授权覆盖预览结果时直接继续。遇到本地修改或同名来源冲突，先确定保留或归档方式，解决后重新预览。
3. 将原样 `preview` 与真实的 `confirmedBy` 写入确认文件。运行 `harness-install install apply --input <确认文件> --request-id <请求ID> --expected-revision <baseRevision>`。来源、目标或修订号变化时重新预览。全局依赖补齐失败时按回执排查后重试。

## 忽略文件

使用 Git 的项目默认合并 [.gitignore](../assets/templates/.gitignore) 中的本地环境、根目录 `/.tmp/`、工具包运行文件和本地 Skill 安装规则。保留项目已有规则及例外，核对合并后的匹配顺序。公开的环境配置样例只放占位值。项目安装记录、扩展快照和已登记的项目状态应与对应资料一同提交。

语言和构建工具规则按实际技术栈选用。先确认输出目录，再按项目布局限定路径。多模块项目分别核对各模块的构建位置，避免忽略同名源码目录或正式交付物。

用户要求调整检索范围时，按需选用以下模板。依赖锁文件是否提交沿用项目约定。

- [.ignore](../assets/templates/.ignore) 过滤覆盖率报告、打包产物和缓存。
- [.rgignore](../assets/templates/.rgignore) 让 ripgrep 在全仓检索时跳过依赖锁文件、`/.project-state/state.json`、`/docs/plans/` 和 `/docs/archives/`。核对登记时用 `project-state summary` 或 `project-state find`。项目另有目录约定时，按相对项目根的准确路径配置，保留开头的 `/`，避免误过滤同名目录。

核对测试夹具、快照、设计资源、决策和复盘仍可检索。查询计划或归档时，直接指定对应目录，例如 `rg --files docs/plans`。
