# S02 从正式知识库构建核心资料包

## 交付

- [构建声明](../../../../pyproject.toml)注册 [BuildPy](../../../../scripts/build_core.py)。钩子核对 `toolkit.json` 的 core 声明，只收集清单和三棵正式目录。声明无效或路径越界抛出 `ValueError`，输入不可读抛出 `OSError`。
- [sdist 清单](../../../../MANIFEST.in)和 `BuildPy.get_source_files` 交付重建输入。wheel 在 `trigrams_toolkit/resources/handbook/core/` 下保留清单及三个根内的相对路径和原始字节。可编辑安装直接读取源码。
- [构建任务](../../../../tasks.py)和[包验收](../../../../scripts/check_package.py)均运行 `verify_contents`。验收使用标准库独立枚举预期路径及字节。[回归测试](../../../../tests/test_core_distribution.py)覆盖隐藏模板、夹带草稿和换行变化。

## 自验

Windows、Python 3.13.4、setuptools 84.2.1。使用 `.tmp/venv-313/Scripts/python.exe`，在 `.tmp/s02-src/` 独立副本上演练新布局。

| 验证 | 结果 |
| --- | --- |
| 根目录 `python tasks.py check` 和 `unittest discover -s tests -p` 分别选择 `test_core_distribution.py`、`test_toolkit_validation.py` | 源码、静态协议、mypy 和 14 项测试通过。 |
| 副本 `python tasks.py build` | sdist 171 个文件，两种 wheel 各 162 个。三份归档中的 66 个资料和附件逐项匹配 `f9d5f65570ea`，清单与源码副本一致。均未夹带草稿、项目私有资料、扩展快照和 Skill 兼容副本。 |
| 副本 `python tasks.py verify-package --skip-business --output ../s02-verify` | 隔离安装、四个入口和 pwsh 检查通过。进程退出后仍可打开三份隐藏模板与参考资料。可编辑安装指向源码，`src/` 下未生成资料副本。 |
| 边界探针 | 拒绝 8 处清单异常、3 处工具包声明异常、缺失资源根、缺构建钩子的 sdist 及篡改模板的 sdist。 |

## 交接

S03 可从 `.tmp/s02-src/dist/` 读取包内布局。S05 迁移正式原文并切换清单，CI 打包输入需覆盖 `scripts/build_core.py`、`toolkit.json` 和 `docs/knowledge/**`。本次仅验证打包和入口，完整业务及升级演练由 S05、S06 执行。
