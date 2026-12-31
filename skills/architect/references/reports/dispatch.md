# 架构可视化汇报派发

新建或修订 ARD 或 Implementation Spec 后，派发 subagent 生成供用户审阅的可视化报告。ARD 单独成页，Implementation Spec 按 Module 单独成页。

1. **派发**：向 subagent 提供维护后的文档、必要引用（修订时可附文档差异供标注变更）及以下规则文件路径：
   - 通用规则：[报告通用指引](report-guide.md)
   - 专项规则：ARD 使用[ARD 报告指引](ard-report.md)，Implementation Spec 使用[Spec 报告指引](implementation-spec-report.md)
2. **交付**：subagent 按指引生成单页 HTML，返回成品路径与核对摘要。主 Agent 在回复中直接附上链接，交由用户审阅。