# Agile 模式调度指引

依据 `summary.md` 组织交付与终验。主 Agent 遵循 `<schedule-rule>`，独占维护 `summary.md` YAML 头 `status`（`pending`/`doing`/`blocked`/`done`）与 Stub 复选框（`[ ]`/`[x]`）。

## 1. 启动与恢复

读取 `summary.md` 及已有的 `review.md`、`Sxx/` 记录。`status` 为 `pending` 或 `blocked` 时置为 `doing`。

复选框与已有记录仅作进度提示，不能替代项目现状。中途接手或断点恢复时，先只读核对工作区改动与关键产物（核实 `[x]` 产物在位未漂移、`[ ]` 是否已有半成品），修正复选框后再确定续跑起点。

## 2. 开发与按需过程审核

Stub 划定交付边界，不强制与开发 subagent 或审核 1:1 绑定。优先遵守 `<schedule-rule>`；无特别规定时按依赖、并行度与上下文边界灵活派发：

- **开发**：独立无文件竞争的 Stub 可并行，小而耦合的串行 Stub 可合并交由同一开发 subagent 连续交付。派发时传入 `summary.md` 路径、Stub 范围、上游交接（如有）及[开发约束文档](dev-constraints.md)绝对路径；仅需跨子代理交接、跨会话留档或即将过程审核时要求落盘 `Sxx/result.md`（及按需 `handoff.md`）。开发自验交付无异常后勾选 `[x]`。
- **过程审核（默认不强制）**：仅在 `<schedule-rule>` 或 Stub 标明检查点，或出现高扇出契约／架构骨架、不可逆高风险边界、开发回报异常风险时，按需派发独立审核 subagent（传入 `summary.md`、待验范围、交付摘要／既有 `Sxx/` 记录及[审核约束文档](review-constraints.md)绝对路径）。

## 3. Plan 总体终验（必需）

全部必要 Stub 勾选 `[x]` 后，派发独立审核 subagent 执行 Plan 总体终验，传入 `summary.md`、各轮开发交付汇总（及按需存在的 `Sxx/` 记录）与[审核约束文档](review-constraints.md)绝对路径。

## 4. 结论与异常处理

- **`pass`**：过程审核通过勾选 `[x]` 并继续；总体终验通过将 `status` 置为 `done`。
- **`rework`**：取消受影响 Stub 勾选，按 `findings/Rxx.md`（`Sxx/findings/` 或根级 `findings/`）派发返工（正交无竞争时可并行）并复验；整体方案偏差或反复不收敛时暂停并报用户。
- **`inconclusive` / 开发缺项受阻**：可补证按 `rework` 处理；缺外部依据、权限或环境依赖时置 `status: blocked` 并报用户。
