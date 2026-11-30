---
description: 审查代码结构，排查跨位置同步、双真相源、隐式全局状态与时序约定等隐式耦合时使用。
---
# Find Hidden Dependencies in Rules, State, and Call Order

- **Goal:** Reject structures where pieces must change together in lockstep without an explicit, compiler- or contract-visible link.
- **Procedure:**
  1. Flag parallel copies across modules that encode the same business rule and silently drift when changed independently; separate modules maintaining independent business mappings over the same shared enum or status are valid, provided each mapping handles variants exhaustively so new members cannot be silently missed.
  2. Flag redundant mutable state and dual sources of truth—such as storing both a collection and its count, or a selected ID and a copied object—that rely on manual synchronization or effects.
  3. Flag modules that communicate through hidden globals, shared mutable singletons, or unowned side-channel files instead of explicit parameters and return contracts.
  4. Flag temporal coupling where callers must know an undocumented call sequence, delay, or setup flag for an operation to work.
- **Exceptions:** Intentional platform-boundary projections (such as client and server schemas) that trace back to a single declared source of truth.
