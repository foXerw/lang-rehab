# tuple 元组

## 学习目标
掌握元组的不可变性、解包与多返回值。

## 精读

先尝试练习，再对照参考实现（`example.py`）检查自己的写法。

```py
def swap_pair(pair):
    a, b = pair
    return (b, a)

def first_last(seq):
    return (seq[0], seq[-1])


if __name__ == '__main__':
    print(swap_pair((1, 2)))
    print(first_last([10, 20, 30]))
```

本节对应 Python 版本：`py3.6`。理解上述代码后，在 `exercise.py` 中按 `TODO` 提示实现相同功能。

## 常见坑

- 对照断言检查返回值和类型。再试一个用例没有覆盖的输入。
- 仔细看 `TODO` 注释的提示，不要改函数签名。
- 如果测试报错，先看错误信息定位问题，再修改 `exercise`。

## 动手

打开 `exercise.py`，按 `TODO` 补完代码，然后：

```bash
python rehab.py run --lang python 08-datastruct-tuple
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [Python 官方文档](https://docs.python.org/3)
- 本节引入版本：py3.6