# CancellationToken

## 学习目标
用 CancellationToken 取消异步操作。

## 精读

先尝试练习，再对照参考实现（`example.cs`）检查自己的写法。

```cs
namespace _30_async_cancellation;

public static class Exercise
{
    public static async Task<bool> IsCancelled(CancellationToken token)
    {
        try { await Task.Delay(10, token); return false; }
        catch (OperationCanceledException) { return true; }
    }
}
```

本节对应 C# 版本：`cs6`。理解上述代码后，在 `exercise.cs` 中按 `TODO` 提示实现相同功能。

## 常见坑

- 对照断言检查返回值和类型。再试一个用例没有覆盖的输入。
- 仔细看 `TODO` 注释的提示，不要改函数签名。
- 如果测试报错，先看错误信息定位问题，再修改 `exercise`。

## 动手

打开 `exercise.cs`，按 `TODO` 补完代码，然后：

```bash
python rehab.py run --lang csharp 30-async-cancellation
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [C# 官方文档](https://learn.microsoft.com/dotnet/csharp)
- 本节引入版本：cs6