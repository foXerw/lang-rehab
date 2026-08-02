# 函数 def

## 学习目标
- 用 def 定义函数。
- 用默认参数（`exp=2`）和关键字参数（`power(exp=3, base=2)`）。
- 理解 return 与 None。

## 精读

```python
def power(base, exp=2): return base ** exp   # 默认参数
power(5)          # 25（exp 用默认）
power(2, 3)       # 8
power(exp=3, base=2)  # 8（关键字参数，顺序可换）
```

无 return 的函数返回 None。

## 常见坑
- **默认参数可变对象**：`def f(x=[])` 共享同一个 list——用 `x=None` + 内部 `x = [] or []`。
- **关键字参数必须在位置参数后**：`f(1, b=2)` 合法；`f(b=2, 1)` 语法错误。

## 动手
补完 `power`（用 `**` 幂运算）和 `safe_divide`（除零返回 None），然后 `track run --lang python 05-basics-functions`。

## 延伸阅读
- [Python 官方文档](https://docs.python.org/3/tutorial/)
- 本节引入标准：py3.6
- 上一节：控制流 if/for/while（）
- 下一节：输入与输出（）
