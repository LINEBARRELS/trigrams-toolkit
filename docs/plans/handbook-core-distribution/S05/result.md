# S05 正式知识库与过渡期分发

## 交付

- [工具包索引](../../../../toolkit.json)指向[正式清单](../../../knowledge/resources.json)。三棵目录是 core 唯一维护源。旧 Skill 入口和 [兼容清单](../../../../skills/resources.json)保留原路径。[Git 属性](../../../../.gitattributes)标明派生范围。现行文档与调用方见[交接记录](handoff.md)。
- [维护入口](../../../../tasks.py)通过 [sync-core-skills](../../../../scripts/core_skills.py) 显式生成兼容材料。[源码检查](../../../../scripts/verify_toolkit.py)只读比较路径和字节。修改或退役已有副本前，核对上次写入时保存在 `.tmp/` 的摘要，或核对 Git HEAD 的正式原文和旧副本。未确认归属、本地修改及目录联接会阻止同步。两个版本号保持不变。
- [CI](../../../../.github/workflows/ci.yml)按清单、正式目录和构建入口决定发版 PR 打包范围。CI 平台检查和 [CLI 发布验收](../../../../.github/workflows/release.yml)检出完整历史，供存量升级演练使用。

## 自验

Windows、Python 3.13.4，使用 `.tmp/venv-313/Scripts/python.exe`。

| 检查 | 结果 |
| --- | --- |
| 与 `f9d5f65570ea` 对照 | 49 条原则、2 份判断、4 份工作方法与 11 个附件在正式库和旧路径逐项匹配。两种显式包加载同一组 55 个 ID，批量正文和顺序相同。 |
| `python tasks.py check`、`sync-core-skills` | 源码、协议及 mypy 通过。主仓兼容材料零更新。临时副本成功补齐清单和隐藏模板，连续两次刷新后拦截了私改。 |
| `check-release --stable-only` 分别检查 `v0.9.0`、`vcli-0.7.0` | 两项通过。`bump 0.9.1 --dry-run` 仅列出工具包和四份清单。 |
| 定向运行 `test_source_catalog.py`、`test_core_skills.py`、`test_core_distribution.py`、`test_toolkit_validation.py` | 28 项通过。Windows 缺少文件符号链接权限，跳过 1 项。目录联接、凭据损坏与丢失、私有文件、重复生成和版本隔离均通过。 |
| 发版 PR 脚本 | 用独立 Git 树代替 PR 两端引用，执行 CI 的 PowerShell 判定。分别单改三种隐藏模板、正式清单或工具包索引时均触发包验收。单改决策文稿时未触发。 |

正式发行包和交错升级由 S06 统一验收。未在线发布。
