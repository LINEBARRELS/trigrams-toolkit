---
description: 引入接口、基类、泛型参数或扩展点时，判断它在当前设计中承担什么职责。
decision: abstraction-and-boundary-depth
question: 当前模块与外部依赖或协作组件之间需要何种抽象隔离深度？
suitable:
  - 模块内部协作、单一具体实现组件或无需测试替身与基础设施解耦的轻量工具代码
---
# Require a Concrete Reason for Abstraction

Introduce an abstraction when at least one current responsibility justifies it:

- Support real variants that already need the same contract.
- Isolate an external dependency that needs to be replaceable or inverted behind a business-owned boundary contract.
- Enforce an invariant that callers would otherwise have to maintain.
- Hide complexity or a required sequence of operations from callers.

A published API or an extension point used by external plugins already has consumers whose contracts must be honored. When the proposed layer would only forward calls and has no responsibility of its own, keep the implementation concrete.
