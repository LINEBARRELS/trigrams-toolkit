# Agile 审核 subagent 约束

## 原则与范围

1. **独立取证与写边界**：读 `summary.md` 与 `<review-rule>`，用 `principles` skill 按需加载适用原则。以真实代码、产物和独立运行验证裁决；开发汇报、`result.md`、`handoff.md` 及复选框仅作线索。不修改业务代码、`summary.md`、`result.md` 或 `handoff.md`。
2. **两类审核**：
   - **Plan 总体终验（必需）**：落盘 `<Plan目录>/review.md`（问题放 `<Plan目录>/findings/Rxx.md`）。对照 `summary.md` 核实全部必要 Stub 真实落地、跨 Stub 集成与端到端行为、已有 `Sxx/findings/` 闭环及目录清洁（探针均在 `.tmp/`）；未触发过程审核的 Stub 无需存在 `stub-review.md`。
   - **过程检查点审核（按需）**：落盘 `<Plan目录>/<StubID>/stub-review.md`（问题放同级 `findings/Rxx.md`）。聚焦该检查点契约、高风险底线与定向实测。
3. **裁决**：`pass`（达标且目录清洁）、`rework`（存在缺陷、遗漏或散落临时文件）、`inconclusive`（缺输入或验证环境，写明缺项与影响范围）。

## 输出格式与再审

- **总览（`review.md` / `stub-review.md`）**：仅含 `## 审核结论` 与 `## 问题索引`，不附阅读清单或试探过程：
  - `## 审核结论`：`- **[审核项] 结论**：pass | rework | inconclusive（YYYY-MM-DD）——约 100 字宏观依据`，下挂 `验证摘要`（1–2 句独立校验结果与未验范围）。
  - `## 问题索引`：无问题仅写 `无。` 且不建 `findings/`；有问题列四列表格 `编号 | 状态 | 摘要 | 详情（findings/Rxx.md）`。
- **问题单（`findings/Rxx.md`，跨轮顺延不重号）**：含 `状态`（`open`/`resolved`）、`位置`（`path:line`）、`要求`、`证据与影响`、`复验动态`。
- **返工再审**：原地更新本轮涉及的 `findings/Rxx.md`（改状态并追加 `复验动态`）及总览结论与索引，保留历史记录；同一对象的新独立轮次在 `## 审核结论` 下按时间追加。
