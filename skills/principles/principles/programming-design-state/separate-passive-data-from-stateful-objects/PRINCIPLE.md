---
description: 设计领域类型时，区分承载数据的记录、计算规则的函数与负责维护局部不变量的状态对象。
---
# Separate Passive Data from Stateful Objects

- **Goal:** Give every type a clear role and decouple state storage from complex domain behavior.
- **Procedure:**
  1. Data types (domain state records, messages, configuration, snapshots, DTOs) expose their fields, represent pure state without business behavior, and prefer immutability.
  2. For multi-entity rules, pure simulations, and multi-stage data pipelines, separate immutable state records from stateless functions that compute next states or derived results, instead of piling cross-cutting domain logic onto entity classes.
  3. When an object owns mutable state or enforces a local invariant on commit (such as atomic balance or inventory checks), hide its mutable fields and expose only minimal invariant-preserving operations; internal rule math can still delegate to pure functions.
  4. Never mix exposed mutable fields with business methods on one type; split it into data records and stateless functions, or hide its fields behind invariant-preserving operations.
- **Exceptions:** Define framework-required entity types (ORM entities, engine components) according to framework conventions, and put business rules elsewhere.
