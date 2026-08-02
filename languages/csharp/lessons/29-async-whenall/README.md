# Task.WhenAll

## 学习目标
并行等待多个 Task。

## 精读

以下是本节的参考实现（`example.cs`），仔细阅读注释和代码结构：

```cs
namespace _29_async_whenall;

public static class Example
{
    public static async Task<int> SumTasks()
    {
        var results = await Task.WhenAll(Task.FromResult(10), Task.FromResult(20));
        return results.Sum();
    }
}
```

本节对应 C# 版本：`cs6`。理解上述代码后，在 `exercise.cs` 中按 `TODO` 提示实现相同功能。

## 常见坑

- 注意 `test` 文件中的**边界断言**——空输入、零值、负数、单元素等情况。
- 仔细看 `TODO` 注释的提示，不要改函数签名。
- 如果测试报错，先看错误信息定位问题，再修改 `exercise`。

## 动手

打开 `exercise.cs`，按 `TODO` 补完代码，然后：

```bash
track run --lang csharp 29-async-whenall
```

测试变绿即掌握。

## 延伸阅读
- [C# 官方文档](https://learn.microsoft.com/dotnet/csharp)
- 本节引入版本：cs6