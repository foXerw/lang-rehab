# 控制流 if/for/while

## 学习目标
用分支与循环控制程序流程。

## 精读

先尝试练习，再对照参考实现（`example.py`）检查自己的写法。

```py
# 完整可运行示例：照着读。
def fizzbuzz(n):
    if n % 15 == 0: return "FizzBuzz"
    if n % 3 == 0: return "Fizz"
    if n % 5 == 0: return "Buzz"
    return str(n)

def sum_evens(limit):
    return sum(i for i in range(limit) if i % 2 == 0)


if __name__ == "__main__":
    for i in range(1, 6):
        print(fizzbuzz(i))    # 1, 2, Fizz, 4, Buzz
    print(sum_evens(10))      # 20
```

本节对应 Python 版本：`py3.6`。理解上述代码后，在 `exercise.py` 中按 `TODO` 提示实现相同功能。

## 常见坑

- 对照断言检查返回值和类型。再试一个用例没有覆盖的输入。
- 仔细看 `TODO` 注释的提示，不要改函数签名。
- 如果测试报错，先看错误信息定位问题，再修改 `exercise`。

## 动手

打开 `exercise.py`，按 `TODO` 补完代码，然后：

```bash
python rehab.py run --lang python 04-basics-control-flow
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [Python 官方文档](https://docs.python.org/3)
- 本节引入版本：py3.6