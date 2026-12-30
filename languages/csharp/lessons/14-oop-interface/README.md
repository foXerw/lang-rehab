# interface

## 学习目标
用 interface 定义契约。

## 精读

先尝试练习，再对照参考实现（`example.cs`）检查自己的写法。

```cs
namespace _14_oop_interface;

public interface IShape { int Area(); }

public class Rectangle : IShape
{
    public int Width { get; }
    public int Height { get; }
    public Rectangle(int w, int h) { Width = w; Height = h; }
    public int Area()
    {
        return Width * Height;
    }
}
```

本节对应 C# 版本：`cs8`。理解上述代码后，在 `exercise.cs` 中按 `TODO` 提示实现相同功能。

## 常见坑

- 对照断言检查返回值和类型。再试一个用例没有覆盖的输入。
- 仔细看 `TODO` 注释的提示，不要改函数签名。
- 如果测试报错，先看错误信息定位问题，再修改 `exercise`。

## 动手

打开 `exercise.cs`，按 `TODO` 补完代码，然后：

```bash
python rehab.py run --lang csharp 14-oop-interface
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [C# 官方文档](https://learn.microsoft.com/dotnet/csharp)
- 本节引入版本：cs8