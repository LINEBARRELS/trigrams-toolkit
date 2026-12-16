# S01 升级基线与分发契约

## 交付

- [旧版本基线](../../../../tests/upgrade_baseline.py)从本地 Git 标签导出 CLI 和 Skill。[运行场景](../../../../tests/runtime/upgrade_case.py)通过四个 CLI 装配扩展、导入项目原则、登记模块与特性、启动任务并记录查询结果。
- [资料来源与身份](../../../implementation-specs/handbook.md#资料来源与身份)约定源码、发行包及入库的边界。[装配规则](../../../implementation-specs/harness-install.md#关键算法与规则)约定安装范围。已同步 DEVTECH、ARD 和两个命令协议，保留登记 ID。

## 自验

Windows、Python 3.13，使用 `.tmp/venv-313/Scripts/python.exe`。

| 命令 | 结果 |
| --- | --- |
| `python -B tests/upgrade_baseline.py` | `v0.9.0` 的 66 个文件逐项匹配 `f9d5f65570ea`。用 `vcli-0.7.0` 查到 55 个 core ID，短名歧义返回 `resource_conflict`，T01 为 `doing`。 |
| `python tasks.py check` | 源码资料、协议和 mypy 通过。 |
| `python -B -m trigrams_toolkit.state.cli validate` | 当前项目登记有效。 |

## 交接

S02–S05 落实契约。S06 在临时目录创建 `UpgradeBaseline`，用 `assets` 核对交付文件，在原 `project` 上将 `observations(project, invoke)` 与 `expected` 比对。旧版命令通过 `invoke` 执行，用户目录见 `env`。基线脚本需本地具备上述 Git 对象。升级与回退由 S06 验证。
