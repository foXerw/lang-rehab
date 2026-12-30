# 函数 def

## 学习目标
定义函数，用默认参数与关键字参数。

## 精读

先尝试练习，再对照参考实现（`example.py`）检查自己的写法。

```py
# 完整可运行示例：照着读。
def power(base, exp=2):
    return base ** exp           # ** 是幂运算

def safe_divide(a, b):
    if b == 0: return None
    return a / b


if __name__ == "__main__":
    print(power(2, 3))      # 8
    print(power(5))         # 25（默认 exp=2）
    print(safe_divide(10, 2))  # 5.0
    print(safe_divide(10, 0))  # None
```

本节对应 Python 版本：`py3.6`。理解上述代码后，在 `exercise.py` 中按 `TODO` 提示实现相同功能。

## 常见坑

- 对照断言检查返回值和类型。再试一个用例没有覆盖的输入。
- 仔细看 `TODO` 注释的提示，不要改函数签名。
- 如果测试报错，先看错误信息定位问题，再修改 `exercise`。

## 动手

打开 `exercise.py`，按 `TODO` 补完代码，然后：

```bash
python rehab.py run --lang python 05-basics-functions
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [Python 官方文档](https://docs.python.org/3)
- 本节引入版本：py3.6