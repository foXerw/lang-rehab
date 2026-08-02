# concurrent.futures

## 学习目标
用 ThreadPoolExecutor。

## 精读

以下是本节的参考实现（`example.py`），仔细阅读注释和代码结构：

```py
from concurrent.futures import ThreadPoolExecutor

def run_task(fn, arg):
    with ThreadPoolExecutor(max_workers=1) as ex:
        return ex.submit(fn, arg).result()

if __name__ == '__main__': print(run_task(lambda x: x*2, 21))
```

本节对应 Python 版本：`py3.6`。理解上述代码后，在 `exercise.py` 中按 `TODO` 提示实现相同功能。

## 常见坑

- 注意 `test` 文件中的**边界断言**——空输入、零值、负数、单元素等情况。
- 仔细看 `TODO` 注释的提示，不要改函数签名。
- 如果测试报错，先看错误信息定位问题，再修改 `exercise`。

## 动手

打开 `exercise.py`，按 `TODO` 补完代码，然后：

```bash
track run --lang python 44-concurrency-concurrent-futures
```

测试变绿即掌握。

## 延伸阅读
- [Python 官方文档](https://docs.python.org/3)
- 本节引入版本：py3.6