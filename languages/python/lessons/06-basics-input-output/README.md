# 输入与输出

## 学习目标
用 print 格式化输出、读写文件。

## 精读

先尝试练习，再对照参考实现（`example.py`）检查自己的写法。

```py
# 完整可运行示例：照着读。
def format_temperature(celsius):
    f = celsius * 9 // 5 + 32
    return f"{celsius}°C = {f}°F"

def word_count(text):
    return len(text.split()) if text.strip() else 0


if __name__ == "__main__":
    print(format_temperature(0))     # 0°C = 32°F
    print(format_temperature(100))   # 100°C = 212°F
    print(word_count("hello world python"))  # 3

    # 文件读写（with 语句自动关闭）
    # with open("test.txt", "w") as f: f.write("hello")
    # with open("test.txt", "r") as f: print(f.read())
```

本节对应 Python 版本：`py3.6`。理解上述代码后，在 `exercise.py` 中按 `TODO` 提示实现相同功能。

## 常见坑

- 对照断言检查返回值和类型。再试一个用例没有覆盖的输入。
- 仔细看 `TODO` 注释的提示，不要改函数签名。
- 如果测试报错，先看错误信息定位问题，再修改 `exercise`。

## 动手

打开 `exercise.py`，按 `TODO` 补完代码，然后：

```bash
python rehab.py run --lang python 06-basics-input-output
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [Python 官方文档](https://docs.python.org/3)
- 本节引入版本：py3.6