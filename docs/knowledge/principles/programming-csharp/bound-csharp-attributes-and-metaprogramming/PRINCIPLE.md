---
description: 在 C# 中定义自定义 Attribute、选择源生成与反射元编程层次、编写表达式树或暴露裁剪与 AOT 契约时使用。
---
# 约束 C# Attribute 与元编程层次

在 C# 中声明元数据特性或引入元编程时，应优先采用编译期方案，严控反射范围并显式声明裁剪契约：

- **Attribute 纯元数据边界：** 自定义 Attribute 只声明静态元数据并显式标注 `[AttributeUsage]`，不承载业务逻辑、服务依赖或可变状态；表达类型能力优先用接口或泛型约束，不以特性标记加程序集扫描替代类型系统。
- **元编程阶梯与源生成：** 能用泛型约束、接口或委托解决的不引入元编程；序列化、正则、日志模板与重复映射优先采用增量 Source Generator（如 `[JsonSerializable]`、`[GeneratedRegex]`、`[LoggerMessage]`），常规业务分派不用 `dynamic` 或运行期反射。
- **反射冷路径与 AOT 契约：** 确需运行期反射时，仅限启动期或冷路径一次性扫描并缓存为强类型委托，不在热路径反复反射调用；涉及反射或动态代码的公开入口应按需标注 `[RequiresUnreferencedCode]`、`[RequiresDynamicCode]` 或 `[DynamicallyAccessedMembers]`。
- **表达式树边界：** `Expression<T>` 仅用于外部解释器翻译（如查询提供程序）或冷路径一次性编译访问器；内存内常规回调与过滤使用 `Func<...>` 委托。
