# dict 字典

## 学习目标
掌握字典的增删查与合并。

## 精读

以下是本节的参考实现（`example.py`），仔细阅读注释和代码结构：

```py
def merge_dicts(d1, d2):
    return {**d1, **d2}

def value_list(d):
    return sorted(d.values(), reverse=True)


if __name__ == '__main__':
    print(merge_dicts({'a': 1}, {'b': 2}))
    print(value_list({'x': 3, 'y': 1}))
```

本节对应 Python 版本：`py3.6`。理解上述代码后，在 `exercise.py` 中按 `TODO` 提示实现相同功能。

## 常见坑

- 注意 `test` 文件中的**边界断言**——空输入、零值、负数、单元素等情况。
- 仔细看 `TODO` 注释的提示，不要改函数签名。
- 如果测试报错，先看错误信息定位问题，再修改 `exercise`。

## 动手

打开 `exercise.py`，按 `TODO` 补完代码，然后：

```bash
track run --lang python 09-datastruct-dict
```

测试变绿即掌握。

## 延伸阅读
- [Python 官方文档](https://docs.python.org/3)
- 本节引入版本：py3.6