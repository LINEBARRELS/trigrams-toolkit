# S04 项目与全局安装范围

## 交付

- [预览输入](../../../../src/trigrams_toolkit/resources/installation/cli.schema.json)和 [CLI 帮助](../../../../src/trigrams_toolkit/installation/installation_help.py)声明可选 `skillScope`。显式值为 `project` 或 `global`，只随 `preview.parameters` 确认。省略时保留旧预览结构和全局行为。应用输入及版本 2 安装记录均不增设第二个范围字段。
- [装配候选](../../../../src/trigrams_toolkit/installation/installation_candidate.py)沿用完整扩展集合校验。显式 `packages` 已含 core 时采用该来源，其余情况通过 S03 的 `core_package(project, schemas)` 取得一个只读来源。预览不调用安装工具。[宿主 Skill 发现](../../../../src/trigrams_toolkit/handbook/skill_sources.py)已移除 `global_core`。
- [应用](../../../../src/trigrams_toolkit/installation/operation_runtime.py)在安装锁内复核预览与冲突，随后按已确认范围调用 [依赖补齐](../../../../src/trigrams_toolkit/installation/global_skills.py) 的 `ensure_dependency_skills(agent, project, *, scope="global")`。沿用宿主目录规则，项目安装限制写入边界，失败抛出 `ProtocolError`，保留原受管文件和记录。回执重放与纯卸载继续跳过依赖补齐。

## 自验

Windows、Python 3.13，使用 `.tmp/venv-313/Scripts/python.exe`。四个模块编译与导入、补齐签名、预览和应用帮助检查通过。`SchemaCatalog` 接受 8 个合法样本，拒绝 15 个非法样本，覆盖省略与显式范围、非法值、应用额外参数和记录越界字段。`python tasks.py check` 通过源码、协议和 mypy 检查。

逻辑装填后，在 `.tmp/s04-src/` 使用 S03 的目标布局，运行 `python tasks.py check` 和 `python -B -m unittest -q test_installation test_extension_links test_global_skills test_game_extension.GameProjectTests.test_installation_and_project_guide_queries`（`PYTHONPATH` 含副本的 `src` 与 `tests`）。27 项通过，无跳过。[扩展测试](../../../../tests/test_extension_links.py)覆盖显式来源、跨来源引用与快照同步。[依赖测试](../../../../tests/test_global_skills.py)覆盖三种宿主、范围隔离、链接、确认、离线回放、纯卸载与失败重试。

另以本机缓存的 Vercel Skills 1.10.1 CLI、临时本地 Skill 源和独立用户目录实测 Codex、Claude Code、Pi 的项目与全局安装。6 组均写入预期目录，另一范围没有新增 Skill，再次补齐均复用已有文件。此项替换了 `npx` 下载与远程源，未访问真实用户 Skill 目录。

## 交接

S05 切换正式原文后，项目安装指引及扩展装配示例应在每次预览显式传入 `"skillScope": "project"`。旧调用省略该字段继续使用全局范围。应用直接提交完整预览和 `confirmedBy`。
