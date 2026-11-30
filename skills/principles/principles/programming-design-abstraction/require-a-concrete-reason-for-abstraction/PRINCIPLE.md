---
description: 评估是否引入接口、基类、泛型参数或扩展点，核对这层抽象在当前设计中承担的职责。
judgementBranches:
  - judgement: abstraction-and-boundary-depth
    branchId: use-concrete-implementation
  - judgement: abstraction-and-boundary-depth
    branchId: isolate-dependency
---
# Require a Concrete Reason for Abstraction

Introduce an abstraction when at least one current responsibility justifies it:

- Support real variants that already need the same contract.
- Isolate an external dependency that needs to be replaceable or inverted behind a business-owned boundary contract.
- Enforce an invariant that callers would otherwise have to maintain.
- Hide complexity or a required sequence of operations from callers.

A published API or an extension point used by external plugins already has consumers whose contracts must be honored. When the proposed layer would only forward calls and has no responsibility of its own, keep the implementation concrete.
