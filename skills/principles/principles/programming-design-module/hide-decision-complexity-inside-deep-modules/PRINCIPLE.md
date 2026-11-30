---
description: 设计模块接口时，判断哪些算法、存储格式或固定调用顺序可以封装在模块内部。
---
# Hide Decision Complexity Inside Deep Modules

- **Goal:** Let callers accomplish their work with little knowledge of the module, keeping complexity inside it.
- **Procedure:**
  1. Describe the module's usage from the caller's perspective: which operations, parameters, and call sequences must the caller know?
  2. If callers must retrieve data and then make decisions themselves, move those decisions into the module that owns the data, exposing intent-level commands or pure state-transition operations (such as `inventory.TryConsume(item)` or `ConsumeInventory(state, item)`) instead of leaking raw read-compare-write steps.
  3. Keep formats, algorithms, storage layout, and caching under the module's control and out of public signatures.
  4. If callers must invoke several operations in a fixed order to obtain a correct result, combine them into one operation or enforce the call order through types.
- **Exceptions:** Formatting and serialization code may read public data from domain types to produce external representations without taking ownership of their domain decisions.
