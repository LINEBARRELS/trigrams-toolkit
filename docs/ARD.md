---
artifact-id: artifact_9O4lkgby9h
---
# Trigrams toolkit ARD

架构层、代码入口与各命令的协议见 [DEVTECH](../DEVTECH.md)。

查询已登记的实现设计时，运行 `project-state related <Module ID>`，从 `data.items` 读取 Artifact 的 `path`。

## CLI 工具层

### project-state（module_KMWjJKo1Gj）

维护项目内的架构实体、正式成果及其关系。

- **entity-registration（feature_pnZtHTlel2）** 登记 Module、Feature 与 Artifact 的身份和归属，回写正式成果的身份声明。
- **entity-query（feature_afI6IsUnSs）** 汇总登记数量，按名称、身份、文稿或归属筛选实体，枚举实体，按 ID 定位正式成果并查询一跳关联。
- **relation-management（feature_rnIufYtKgp）** 增删已声明的额外关系，校验端点和关系约束。
- **registry-validation（feature_eqGM5t4svq）** 检查架构索引中的身份、归属及关系，核对正式成果的声明。

### plan-toolkit（module_NYm9eZ5V96）

校验与调度 `flow` 模式的 Plan，维护 Plan、Task 和 Stub 的进展。

- **plan-validation（feature_3paDh7pBMn）** 校验文稿、依赖和完成路径，按需将声明同步到 `plan.json`。
- **task-readiness（feature_FLzP7wEskv）** 根据 Task 和 Stub 前置条件计算可开工的 Task，并返回等待原因。
- **progress-inspection（feature_iet4S4IOIE）** 查看 Plan 或 Task 的状态与交接信息。查询单个 Task 时定位其引用的 Spec。
- **status-transitions（feature_nYo3Pqyz5e）** 变更 Plan 或 Task 的状态，按 Task 状态推导 Stub 阶段。

### handbook（module_Pt5qVN2BUA）

提供 workbook、principle 与 judgement 的资料目录和正文，维护项目的正式原则入口。

- **resource-discovery（feature_rQAo5JcTnZ）** 从包内或源码 core、扩展快照和项目声明发现资料，按类型或 scope 枚举，定位原文。
- **resource-loading（feature_wbruouB6JZ）** 按 ID 或唯一短名批量加载正文，解析 workbook 的递归 `includes`。
- **resource-validation（feature_rhl5IHnVD4）** 校验资料目录结构、文件头、身份、judgement 分支引用及 workbook 的 `includes`。
- **principle-import（feature_AdWOtucY6H）** 按当前项目的资料归属将已审定的原则草稿写入正式库，维护项目资源声明。

### harness-install（module_0PrfHPUumY）

装配项目的扩展资料及受管文件，按明确路径归档旧状态和材料。

- **extension-installation（feature_esdxDit3vQ）** 预览并应用扩展装配变更，维护项目安装记录、扩展快照与受管文件。
- **global-skill-installation（feature_ulLF4q6pXl）** 应用装配时在选定的项目或全局范围补齐目标 agent 缺少的依赖 Skill。
- **project-archive（feature_27G4Cs2L2k）** 归档指定的项目内文件和目录，保留原相对路径。
