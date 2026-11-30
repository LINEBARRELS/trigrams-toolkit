---
description: 管理可变状态、共享资源释放生命周期或并发同步策略时使用。
decision: state-and-behavior-modeling
question: 当前目标代码的核心状态与业务行为采用哪种组织方式？
suitable:
  - 管理局部可变不变量、并发同步或资源生命周期的内聚状态拥有者与通用基础设施
---
# Assign a Single Owner to Mutable State

- **Goal:** Make the source of every change to mutable state traceable.
- **Procedure:**
  1. Assign a single owner to each piece of mutable state. Only the owner may modify it; other code reads and writes through the owner's operations.
  2. Do not introduce writable global variables, singletons with writable fields, or module-level mutable state. When state must be shared, create it in the composition root and pass it to its consumers.
  3. Assign owners to resources (files, connections, event subscriptions, background tasks) as well. The owner is responsible for releasing or stopping them.
  4. When multiple threads or coroutines access the same state, choose the synchronization approach during design: read-only sharing, message passing, or locking managed by the owner.
- **Exceptions:** Process-wide constants, configuration that is read-only after startup, and log output.
