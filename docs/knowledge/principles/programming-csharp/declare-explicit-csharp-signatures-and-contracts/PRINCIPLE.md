---
description: 在 C# 中声明公开方法签名、可空性、失败契约、异步与流式取消契约或避免隐藏构造函数依赖时使用。
---
# 显式声明 C# 签名与失败异步契约

编写 C# 公开签名、属性与类型结构时，应明确表达可空性、失败与异步契约并显式声明依赖：

- **可空性：** 签名中的 `?` 只标在确实可能为空的参数和返回值上；可空标注不提供运行时检查，公开入口仍应校验外部输入。
- **失败语义：** 可预期的失败用 `bool TryXxx(..., out T result)` 或可空返回值表达；违反调用前提时抛出 `ArgumentException` 系列异常。受约束领域值类型在构造函数守卫内部不变量，同时提供返回 `bool` 的 `TryParse`／`TryCreate` 边界解析入口处理未验证输入。
- **异步与流式签名：** 异步操作返回 `Task`／`Task<T>`，高频且常同步完成的路径可返回 `ValueTask`；异步流式产出序列宜返回 `IAsyncEnumerable<T>`（配合 `[EnumeratorCancellation] CancellationToken`）替代全量缓冲 `Task<List<T>>`；可取消操作的末尾参数为 `CancellationToken`，`async void` 仅用于要求 `void` 的事件处理器。
- **可见性、泛型与依赖：** 默认使用最小可见性（`private` → `internal` → `public`）；只产出不消费的泛型接口标 `out`、只消费不产出标 `in`，并显式声明 `notnull`/`unmanaged` 等泛型约束；构造函数依赖显式声明，不用服务定位器隐藏依赖。
