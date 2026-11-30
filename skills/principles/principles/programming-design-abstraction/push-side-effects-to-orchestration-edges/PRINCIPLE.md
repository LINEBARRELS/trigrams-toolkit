---
description: 分离纯规则计算与文件、网络、状态修改等副作用时使用。
decision: state-and-behavior-modeling
question: 当前目标代码的核心状态与业务行为采用哪种组织方式？
suitable:
  - 核心业务实体的状态定义、跨实体规则计算或主循环纯逻辑演进
  - 需支持不可变传递、快照序列化或多阶段数据变换流水线的领域模型
---
# Push Side Effects to Orchestration Edges

- **Goal:** Make most logic understandable and testable from its inputs and outputs alone.
- **Procedure:**
  1. Express rule calculations as functions that accept data and return results without reading or writing external state.
  2. Concentrate side effects (writing files, sending requests, modifying shared state, publishing events) in orchestration and external interaction code.
  3. A function should either modify state or return information. When it genuinely needs to do both, such as dequeuing an item, make the side effect explicit in its name.
  4. Do not use output parameters to return results.
- **Exceptions:** Language-idiomatic Try patterns (such as the `out` parameter in C# `TryParse`) and atomic state-machine or container transitions whose names explicitly state the mutation (such as `Dequeue` or `TryConsume`) may retain combined read-and-update signatures.
