---
artifact-id: artifact_xwOWvbSuDw
---
# Trigrams toolkit 技术设计

## 技术栈与工程组织

四个命令行工具共用 Python 3.11+ 包 `trigrams-toolkit`，通过 Setuptools 打包。PyYAML 读取 YAML，ruamel.yaml 维护正式文稿的 YAML 头。jsonschema 校验 JSON 数据，referencing 解析 JSON Schema 引用。包入口和依赖版本见 [`pyproject.toml`](pyproject.toml)。

CLI 包通过 PyPI 发布，携带核心资料。Vercel skills 将 Skill 安装到项目或全局。`harness-install` 按选定范围调用 `npx` 补齐依赖。安装方式见[开发与接入](docs/getting-started.md)。

## 应用架构

### CLI 工具层

CLI 工具层以 `src/trigrams_toolkit/` 为工程载体。每个命令对应一个 Module，以各自的 `main` 为组合根，解析外部输入并调用模块内部服务。

| Module | 组合根 | 命令协议 |
| --- | --- | --- |
| `project-state` | `state/cli.py:main` | [Project State 协议](src/trigrams_toolkit/resources/state/PROTOCOL.md) |
| `plan-toolkit` | `plan/cli.py:main` | [Plan 调度与状态契约](src/trigrams_toolkit/resources/plan/PROTOCOL.md) |
| `handbook` | `handbook/cli.py:main` | [Handbook 协议](src/trigrams_toolkit/resources/handbook/PROTOCOL.md) |
| `harness-install` | `installation/harness_install.py:main` | [项目资源装配与归档协议](src/trigrams_toolkit/resources/installation/PROTOCOL.md) |

四个 Module 共用 `project_context/` 中的项目根解析和 `shared/` 中的路径检查、序列化、校验与文件发布。命令声明、JSON Schema 和核心类型随 `resources/` 发布。

`project-state`、`plan-toolkit` 和 `handbook` 从当前目录向上查找 `.agents/harness.json`，未找到时使用当前目录。`harness-install` 使用当前目录作为项目根。各 Git worktree 使用各自的项目根。

### 模块协作

- `plan-toolkit` 查看单个 Task 的交接信息时调用 `project-state` 的 `locate_identity`，按 ID 定位 Task 引用的 Spec。
- `handbook` 和 `project-state` 读取 `harness-install` 维护的 `.agents/harness.json` 和扩展快照，分别发现资料及类型。`project-state` 复用 `handbook` 的扩展声明读取逻辑。
- `handbook` 从[核心资料清单](docs/implementation-specs/handbook.md#资料来源与身份)发现 core。构建从正式知识库收集资料。运行时只使用一个 core 来源。
- `harness-install` 与 `handbook` 共享 core 来源选择规则，复用 `GuideCatalog` 校验待装配资料及其引用。

## 关键功能设计

- `project-state` 在 `.project-state/state.json` 保存架构索引，通过稳定 ID 定位正式文稿。
- `plan-toolkit` 从 Plan 文稿编译 `plan.json`，在该文件中保存调度快照和当前进展。调度将 Task 依赖和 Stub 前置条件合成一张图，按拓扑顺序检验完成路径。
- `handbook` 按资源 ID 读取资料。批量加载时先返回 workbook 的依赖，再返回引用者，并在整批结果中按 ID 去重。
- `harness-install` 先预览受管路径的变更，再在应用时复核安装基线。应用保存备份及回执，写入失败时回退已尝试的文件变更。

## 核心术语

- **架构层（Architecture Layer）** 归并处于同一运行边界的 Module。
- **Module** 对应一个命令行工具及其负责的能力。
- **Feature** 表示 Module 内的一项行为职责。
- **Artifact** 指以稳定 ID 登记的正式成果。

模块和功能索引见 [ARD](docs/ARD.md)。core 资料与扩展快照的定义见[项目术语](AGENTS.md#项目术语)。
