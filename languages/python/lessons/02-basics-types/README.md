# 变量与基本类型

## 学习目标
- 认识 Python 四种基本类型：int / float / str / bool。
- 理解动态类型：变量无类型声明，值的类型决定一切。
- 用 type() 查询类型。

## 精读

Python 变量不需要声明类型——赋什么就是什么（动态类型）：

```python
x = 42          # int
x = "hello"     # 同一个变量变成 str（合法！）
type(x)         # <class 'str'>
type(x).__name__  # 'str'
```

四种基本类型：int（整数）、float（浮点）、str（字符串）、bool（True/False）。

类型转换：`int("42")`、`str(42)`、`float("3.14")`、`bool(0)`（False）。

## 常见坑
- **整数除法**：`/` 返回 float（`7/2 == 3.5`），`//` 整除（`7//2 == 3`）。
- **bool 是 int 的子类**：`True == 1`、`False == 0`；`isinstance(True, int)` 为 True。
- **None 不是 False**：`None` 是 NoneType，不是 bool（但 `if None:` 为假）。

## 动手
打开 `exercise.py`，用 `type(value).__name__` 补完 `type_name`，然后 `track run --lang python 02-basics-types`。

## 延伸阅读
- [Python 官方文档](https://docs.python.org/3/tutorial/)
- 本节引入标准：py3.6
- 上一节：Hello, World 与 print（）
- 下一节：字符串与切片（）
