---
description: 在 C# 中实现异步调用、ValueTask 消费、异步并发同步、取消令牌传递、资源释放或长生命周期事件订阅时使用。
---
# 传递 C# 异步取消并明确管理资源与异常

实现 C# 异步链路、并发同步、资源生命周期与异常边界时，应保持非阻塞执行、完整传递取消并严格对齐资源所有权：

- **异步链路与 ValueTask：** 异步调用全程使用 `await`，不用 `.Result` 或 `.Wait()` 阻塞线程；`ValueTask` 仅可 `await` 一次且不可并发或未完成时阻塞读取，需多次消费或组合等待前应单次调用 `.AsTask()`；通用类库内部 `await` 宜配置 `ConfigureAwait(false)`。
- **取消传播与并发原语：** 沿调用链传递 `CancellationToken`，不将取消转为成功结果；无 `await` 短临界区用 `lock`（.NET 9+ 优先 `System.Threading.Lock`），跨 `await` 互斥用 `SemaphoreSlim`，异步生产消费用 `Channel<T>`。
- **资源所有权：** 自己拥有的资源用 `using`、`await using` 或明确释放流程管理；借用的资源不擅自释放；长生命周期的事件订阅应在拥有者释放时解除。
- **异常边界：** 只在能恢复或转换语义的边界捕获异常；重新抛出用 `throw;` 保留原始堆栈，转换异常时将原异常作为 `innerException` 传入。
