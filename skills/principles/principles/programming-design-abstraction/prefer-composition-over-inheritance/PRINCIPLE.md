---
description: 建模对象本质分类与状态能力装配、在业务实体组合与架构或类型继承之间做设计取舍时使用。
---
# Prefer Composition over Inheritance

- **Goal:** Model domain state and capabilities with composition ("what it has and can do"), reserving inheritance for true type identity ("what it is"), type discrimination, and architectural spines.
- **Procedure:**
  1. Use composition for core business entities and evolving domain rules: assemble mutable state, orthogonal capabilities, and shared logic as separate data records, components, or functions rather than building class hierarchies for domain variants.
  2. Express open behavioral polymorphism (fixed operations, open implementations) through interfaces, protocols, or function types; never inherit from a concrete class merely to reuse code or fields.
  3. Reserve class inheritance for two roles: shallow taxonomic or closed hierarchies used for type discrimination and pattern matching (such as `sealed` variant records, AST nodes, or exception trees), and macro architectural or tool base classes that enforce a fixed lifecycle contract under strict Liskov Substitution.
  4. In open hierarchies, a base class must neither depend on nor know about its derived classes.
- **Exceptions:** Follow framework conventions for prescribed extension points (such as subclassing engine base classes or UI controls), while delegating business logic inside them to composed components or functions.
