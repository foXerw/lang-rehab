# 装饰器

## 学习目标
用装饰器增强函数行为。

## 精读

先尝试练习，再对照参考实现（`example.py`）检查自己的写法。

```py
def shout(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return result.upper()
    return wrapper


if __name__ == '__main__':
    @shout
    def greet(name):
        return f"hello {name}"
    print(greet("ada"))  # HELLO ADA
```

本节对应 Python 版本：`py3.6`。理解上述代码后，在 `exercise.py` 中按 `TODO` 提示实现相同功能。

## 常见坑

- 对照断言检查返回值和类型。再试一个用例没有覆盖的输入。
- 仔细看 `TODO` 注释的提示，不要改函数签名。
- 如果测试报错，先看错误信息定位问题，再修改 `exercise`。

## 动手

打开 `exercise.py`，按 `TODO` 补完代码，然后：

```bash
python rehab.py run --lang python 16-funcs-decorators
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [Python 官方文档](https://docs.python.org/3)
- 本节引入版本：py3.6