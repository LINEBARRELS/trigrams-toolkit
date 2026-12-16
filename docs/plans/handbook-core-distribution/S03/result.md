# S03 资料发现、入库和原文定位

## 交付

- [核心来源](../../../../src/trigrams_toolkit/handbook/core.py)向目录查询与 S04 装配预览提供 `core_package(project, schemas) -> ProviderPackage`。一次选取一个来源，顺序为目标工具包工作树、CLI 自身源码树、发行包。S04 显式提供 core 时沿用所选包。
- [原则入库](../../../../src/trigrams_toolkit/handbook/principle_import.py)通过 `toolkit_core_declaration` 核对目标工作树。只有该树拥有正式库时才按 core 身份预检，保留清单原字节。普通项目沿用项目声明合并流程。已声明的来源无效时拒绝写入。[项目类型](../../../../src/trigrams_toolkit/state/providers.py)沿用原有两个项目声明位置，核心类型仍由随包类型文件提供。
- [目录](../../../../src/trigrams_toolkit/handbook/guides.py)实现 `GuideCatalog.locate(identity)`。只读[命令](../../../../src/trigrams_toolkit/resources/handbook/commands.json)和 [Schema](../../../../src/trigrams_toolkit/resources/handbook/guides.schema.json)约定输出为完整 ID 和绝对入口路径。短名解析、歧义和缺失错误沿用 `resolve`，不展开依赖。

## 自验

Windows、Python 3.13.4，使用 `.tmp/venv-313/Scripts/python.exe`。正式资料由 S05 迁移，本阶段使用 `.tmp/s03-src/` 的独立源码副本，套用 S02 的清单与三棵目录。

| 验证 | 结果 |
| --- | --- |
| `python tasks.py check` | 源码目录、协议和 mypy 通过。两项新增 Schema 接受 4 个合法样本，拒绝 7 个非法样本。 |
| `unittest discover` 定向运行 [资料测试](../../../../tests/runtime/test_resource_import.py)、项目声明、命令帮助、项目状态与游戏扩展查询 | 覆盖归属、无效清单、只读定位、创建和替换、写入失败保护与项目类型隔离。Windows 缺少文件符号链接权限，跳过 1 项原有链接测试。目录联接越界用例通过。 |
| 临时适配 `test_source_catalog.py` | 7 项通过，同一权限限制跳过 1 项。S05 同步正式夹具，需复制 `src/trigrams_toolkit/handbook/cli.py` 作为源码树入口。 |
| `python tasks.py build`、`python tasks.py verify-package --skip-business`、独立 CLI 探针 | wheel 和可编辑安装在无 Skill 的临时用户目录均发现一份 core、55 个 ID。进程退出后可读 `project-setup` 的参考资料及 3 个隐藏模板。编辑源码后仅可编辑安装立即反映变化。旧 Skill 残留和宿主切换不影响选源。 |

S04 负责切换装配预览并移除 `global_core`。S05 切换正式清单后重验主工作树，S06 负责多工具存量项目升级与回退。
