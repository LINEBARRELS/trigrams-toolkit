---
description: 在已有仓库中修改实现或设计新模块时，查找可复用的能力，核对受影响目录的组织、命名和分层约定。
judgementBranches:
  - judgement: codebase-change-strategy
    branchId: preserve-boundary
  - judgement: codebase-change-strategy
    branchId: design-boundary
---
# Follow Existing Repository Conventions

- **Goal:** Keep new structure consistent with the existing repository and avoid duplicating existing capabilities.
- **Procedure:**
  1. Before designing, inspect the structure, naming, and layering of the affected directories, along with the public interfaces of related modules.
  2. Search the repository for types, functions, or modules with the same responsibility. When responsibilities match, reuse or extend the existing implementation instead of creating a parallel one.
  3. Follow existing conventions for directory organization, naming, and error handling.
