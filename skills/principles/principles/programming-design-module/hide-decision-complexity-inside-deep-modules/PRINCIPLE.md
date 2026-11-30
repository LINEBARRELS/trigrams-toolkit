---
description: 设计模块调用方式、收拢内部算法格式或消除固定调用顺序时使用。
decision: state-and-behavior-modeling
question: 当前目标代码的核心状态与业务行为采用哪种组织方式？
suitable:
  - 管理局部可变不变量、并发同步或资源生命周期的内聚状态拥有者与通用基础设施
  - 收拢内部算法、存储格式或固定调用时序契约的模块公开边界
---
# Hide Decision Complexity Inside Deep Modules

- **Goal:** Let callers accomplish their work with little knowledge of the module, keeping complexity inside it.
- **Procedure:**
  1. Describe the module's usage from the caller's perspective: which operations, parameters, and call sequences must the caller know?
  2. If callers must retrieve data and then make decisions themselves, move those decisions into the module that owns the data, exposing intent-level commands or pure state-transition operations (such as `inventory.TryConsume(item)` or `ConsumeInventory(state, item)`) instead of leaking raw read-compare-write steps.
  3. Keep formats, algorithms, storage layout, and caching under the module's control and out of public signatures.
  4. If callers must invoke several operations in a fixed order to obtain a correct result, combine them into one operation or enforce the call order through types.
- **Exceptions:** Formatting and serialization code exists to produce representations of data from other types.
