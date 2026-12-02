# C# / .NET 强可转化原则（static）

下列规模检查与 principle 的核心条款可直接转化为 C# 编译器、Roslyn 分析器与架构测试的确定性检查。规模档位与豁免见 [code-size-and-nesting.md](../code-size-and-nesting.md)；其余内置原则配置前通过 `handbook load` 读取对应正文核对例外条件。

## 代码规模与嵌套检查（[code-size-and-nesting.md](../code-size-and-nesting.md)）

- **验证工具**：Roslyn 代码度量分析器（如 .NET 内置代码度量、SonarAnalyzer 或自定义 Roslyn Analyzer）。
- **映射方向**：
  - 声明参数上限 → 方法与构造函数参数数量规则（`ref`、`out`、`in`、`params` 与扩展方法 `this` 按静态规则计数，泛型类型参数与末尾 `CancellationToken` 不记入参数统计数量）。
  - 手写源文件物理行上限与方法有效行上限 → 文件行数与方法行数度量规则（排除 `*.g.cs`、`*.Designer.cs` 等生成文件；若工具默认将仅含花括号的行计入有效行，按 Allman 风格从宽配置或以实际语句复杂度为准）。
  - 控制流嵌套深度上限 → 嵌套深度／认知复杂度规则（同级 `else if`／`case` 及 `using`、`try`／`catch`／`finally`、`lock` 块不记入嵌套深度）。
- **档位参数**：按用户选定档位填入 [code-size-and-nesting.md](../code-size-and-nesting.md) 中 `personal` / `small` / `medium`（默认）/ `large` 对应数值。

## `core:principle:programming-csharp/propagate-csharp-async-cancellation-and-dispose-resources`

- **验证工具**：.NET Code Analyzers + `Microsoft.VisualStudio.Threading.Analyzers`。
- **映射方向**：
  - 禁止同步阻塞异步链路 → 拦截 `.Result`、`.Wait()` 与 `.GetAwaiter().GetResult()` 的分析器规则。
  - 约束 `ValueTask` 消费与类库 `ConfigureAwait` → 启用正确消费 `ValueTask` 的分析器规则（如 `CA2012`）；通用类库按需启用 `ConfigureAwait(false)` 规则（`CA2007`）。
  - 沿调用链传递取消令牌 → 强制转发 `CancellationToken` 的分析器规则。
  - 显式释放拥有资源 → 检查 `IDisposable`／`IAsyncDisposable` 未释放与 `using` 管理的分析器规则。
  - 异常重抛保留堆栈 → 拦截 `throw ex;` 破坏原始堆栈的分析器规则。
- **注意**：`ValueTask` 重复/并发 `await`、异步并发原语（`lock`/`SemaphoreSlim`/`Channel<T>`）选型、借用资源归属区分与长生命周期事件订阅解绑，静态分析仅能覆盖常见模式，仍应在 Review 中复核。

## `core:principle:programming-csharp/keep-csharp-method-bodies-exhaustive-and-materialized`

- **验证工具**：C# 编译器（Roslyn）+ .NET Code Analyzers。
- **映射方向**：
  - 可空引用与空值断言 → 启用可空引用上下文并将可空相关警告升错；拦截无依据的 `!` 空值宽容运算符（或要求行级豁免说明）。
  - 模式匹配与穷尽分派 → 将 `switch` 表达式非穷尽编译器警告升为错误；启用模式匹配代码样式规则（如 `IDE0019`、`IDE0020`、`IDE0078`，按项目 SDK 版本核验）替代 `as` 判空与冗余类型强转。
  - 避免 LINQ 重复枚举 → 启用检测 `IEnumerable<T>` 多次枚举的分析器规则，督促在多次遍历前物化。

## `core:principle:programming-design-module/keep-module-dependencies-acyclic`

- **验证工具**：.NET 多项目程序集引用（编译器天然禁止程序集级循环依赖）+ `NetArchTest.Rules` / `ArchUnitNET`。
- **映射方向**：
  - 多程序集拆分时，编译器直接阻断程序集间循环依赖。
  - 优先依据 `docs/ARD.md` 的模块划分，在单程序集内对跨模块命名空间通过架构测试校验模块依赖图无环（允许单模块内部类型互引用）。

## `core:principle:programming-design-architecture/point-dependencies-inward-toward-business-decisions`

- **验证工具**：多程序集引用边界 + `NetArchTest.Rules` / `ArchUnitNET`。
- **映射方向**：
  - 优先依据 `DEVTECH.md`（“应用架构”）与 `docs/ARD.md` 识别各架构层及模块对应的程序集或命名空间，尚无架构文档时按实际代码结构识别。
  - 按允许依赖方向配置全局边界规则：禁止核心领域与编排层引用 UI、存储、网络、框架与具体第三方 SDK 命名空间，守住依赖倒置与组合根装配边界。

## `core:principle:programming-design-repo/name-shared-code-by-domain-knowledge`

- **验证工具**：`NetArchTest.Rules` / `ArchUnitNET` 或 `.editorconfig` 命名规则。
- **映射方向**：
  - 拦截新增的 `Utils`、`Helpers`、`Common`、`Misc` 等泛化类名或命名空间。
  - 存量项目已有历史杂物间类型时，将其加入既有豁免列表，仅阻止继续新增。
